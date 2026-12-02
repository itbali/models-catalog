"""Каталог моделей: models.json → таблицы и заметки в README.md (между метками catalog:start / catalog:end).

    python3 catalog.py            пересобрать README из models.json
    python3 catalog.py --sizes    замерить место на диске (du -L), записать в models.json и пересобрать README
    python3 catalog.py --check    README совпадает с models.json, локальные пути на месте; код 1, если нет
    python3 catalog.py --links    проверить, что все ссылки отвечают 200

Только стандартная библиотека."""
import json
import subprocess
import sys
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
DATA, README = HERE / "models.json", HERE / "README.md"
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"
KINDS = [("voice", "Голос"), ("stress", "Ударения"), ("asr", "Распознавание речи"), ("audio", "Обработка звука"),
         ("image", "Картинки"), ("sound", "Музыка и звуки"), ("text", "Текст и агенты"), ("other", "Прочее"),
         ("llm", "Локальные LLM (LM Studio)"), ("outside", "Вне YouTube")]
STATUS = {"main": "основная", "spare": "запасная", "niche": "в деле", "rare": "изредка", "idle": "в коде не найдена",
          "watch": "на примете", "retired": "выбыла"}
APART = [("watch", "На примете (не установлены)"), ("retired", "Выбывшие")]
SIZE_DRIFT = 0.15


def load():
    return json.loads(DATA.read_text())


def full(p):
    return Path(p).expanduser()


def short(p):
    return p.replace("~/Projects/YT/", "YT/")


def gb(x):
    return "—" if x is None else (f"{x:.1f}".replace(".", ",") + " ГБ" if x >= 0.1 else f"{x * 1024:.0f} МБ")


def measure(m):
    """Гигабайты на диске по всем путям модели; None — пути нет. В кэше Hugging Face файлы лежат в общем hub/blobs,
    а в папке модели только ссылки: там считаем snapshots по ссылкам (-L). Остальное — без -L, чтобы ссылка внутри
    папки на её же файл не считалась дважды."""
    total, seen = 0, False
    for p in m["paths"]:
        f = full(p)
        if f.exists():
            seen = True
            snaps = f / "snapshots"
            cmd = ["du", "-skL", str(snaps)] if snaps.is_dir() else ["du", "-sk", str(f)]
            total += int(subprocess.run(cmd, capture_output=True, text=True).stdout.split()[0])
    return round(total / 1024 / 1024, 2) if seen else None


def label(url):
    for key, name in (("huggingface.co", "HF"), ("github.com", "GitHub"), ("arxiv.org", "arXiv")):
        if key in url:
            return f"{name}: {url.rstrip('/').split('/', 3)[-1]}" if name != "arXiv" else name
    return url.split("/")[2]


def cell(s):
    return (s or "—").replace("|", "\\|")


def table(rows):
    out = ["| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |", "|---|---|---|---|---|---|"]
    for m in rows:
        links = " · ".join(f"[{label(u)}]({u})" for u in m["links"]) or "—"
        size = gb(m.get("size_gb")) if m["runs"] == "local" and m["paths"] else ("облако" if m["runs"] == "cloud" else "—")
        out.append(f"| [{cell(m['name'])}](#{m['id']}) | {cell(m['about'])} | {cell(m['use'])} | {STATUS[m['status']]} | "
                   f"{size} | {links} |")
    return out


def notes(m):
    out = [f'<a id="{m["id"]}"></a>', f"### {m['name']}", ""]
    lic = m["license"]
    for title, val in (("Что это", m["about"]), ("Для чего у нас", m["use"]), ("Кто берёт", ", ".join(m["used_by"]) or None),
                       ("Где", ", ".join(f"`{p}`" for p in m["paths"]) or ("облако" if m["runs"] == "cloud" else None)),
                       ("Лицензия", f"[{lic['name']}]({lic['url']})" if lic.get("url") else lic["name"]),
                       ("Запуск", m.get("run") and f"`{m['run']}`"),
                       ("Память", m.get("memory")), ("Скорость", m.get("speed")), ("Подробнее", m.get("docs") and f"`{m['docs']}`")):
        if val:
            out.append(f"- **{title}:** {val}")
    out += [f"- {n}" for n in m["notes"]]
    return out + [""]


def render(d):
    ms = d["models"]
    local = [m for m in ms if m["runs"] == "local" and m["status"] not in ("retired", "watch")]
    total = sum(m.get("size_gb") or 0 for m in local)
    out = [START, "", f"Локальных моделей на диске: {len(local)}, вместе {gb(total)}"
           + (f" (замер {d['measured']})." if d.get("measured") else "."), ""]
    order = []
    for kind, title in KINDS:
        rows = [m for m in ms if m["kind"] == kind and m["status"] not in ("retired", "watch")]
        if rows:
            out += [f"## {title}", ""] + table(rows) + [""]
            order += rows
    for status, title in APART:
        rows = [m for m in ms if m["status"] == status]
        if rows:
            out += [f"## {title}", ""] + table(rows) + [""]
            order += rows
    out += ["## Заметки по моделям", ""]
    for m in order:
        out += notes(m)
    return "\n".join(out).rstrip() + "\n\n" + END


def spliced(d):
    text = README.read_text()
    a, b = text.index(START), text.index(END) + len(END)
    return text[:a] + render(d) + text[b:]


def check(d):
    bad = []
    if README.read_text() != spliced(d):
        bad.append("README отстал от models.json — запустите python3 catalog.py")
    for m in d["models"]:
        if m["runs"] != "local" or m["status"] in ("retired", "watch"):
            continue
        for p in m["paths"]:
            if not full(p).exists():
                bad.append(f"{m['id']}: нет пути {p}")
        now, was = measure(m), m.get("size_gb")
        if now and was and abs(now - was) / was > SIZE_DRIFT:
            print(f"{m['id']}: размер {gb(was)} → {gb(now)} — обновите: python3 catalog.py --sizes")
    for b in bad:
        print(b)
    return 1 if bad else 0


def links(d):
    urls = sorted({u for m in d["models"] for u in m["links"] + ([m["license"]["url"]] if m["license"].get("url") else [])})
    bad = 0
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "models-catalog-check"})
            code = urllib.request.urlopen(req, timeout=20).status
        except Exception as e:  # noqa: BLE001 — любой отказ сети — это непроверенная ссылка
            code = getattr(e, "code", type(e).__name__)
        if code != 200:
            bad += 1
            print(code, u)
    print(f"ссылок: {len(urls)}, не 200: {bad}")
    return 1 if bad else 0


def main(args):
    d = load()
    if "--check" in args:
        return check(d)
    if "--links" in args:
        return links(d)
    if "--sizes" in args:
        for m in d["models"]:
            if m["runs"] == "local" and m["paths"]:
                m["size_gb"] = measure(m)
        d["measured"] = date.today().strftime("%d.%m.%Y")
        DATA.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    README.write_text(spliced(d))
    print(f"README.md: {len(d['models'])} моделей")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
