# Каталог моделей

Нейросети каналов YT на этом Mac, локальные и облачные. Опись по поиску 02.12.2026: веса в домашней папке и вызовы API в коде YT. Для каждой здесь записано:
- что это за модель, для чего она нам и кто её берёт;
- где лежит и сколько места занимает;
- лицензия и ссылки (Hugging Face, GitHub);
- заметки из проб вслепую и из работы, с датами.

Это опись, а не хранилище. Весов здесь нет: они лежат в `tts-models`, `music-models`, `image-models` и кэше Hugging Face.
Как работать с голосом и звуком, расписано в README этих наборов; здесь на них только ссылки.

## Как обновлять

Данные лежат в `models.json`, а таблицы и заметки ниже собираются из него. Руками между метками не править.

```bash
python3 catalog.py            # пересобрать README из models.json
python3 catalog.py --sizes    # замерить место на диске и пересобрать
python3 catalog.py --check    # README совпадает с данными, пути на месте (код 1 — нет)
python3 catalog.py --links    # все ссылки отвечают 200
```

**Новая модель:**
- запись в `models.json`: `id`, `kind`, `status`, `paths`, лицензия по файлу LICENSE или метке карточки, ссылки;
- потом `--sizes` и коммит.

**Модель выбыла:** `status: "retired"`, `paths: []`, а в заметки — почему и когда.

**Статусы:**
- **основная** — ей пользуются по умолчанию;
- **запасная** — включается явно;
- **в деле** — работает в одном-двух проектах под свою задачу;
- **изредка** — была в пробе или нужна навыку;
- **в коде не найдена** — лежит на диске, но ни проекты, ни навыки её не зовут;
- **на примете** — не установлена;
- **выбыла** — проиграла пробу или заменена.

## Память: 24 ГБ на всех

- **drama-3** держит 14–17 ГБ и отпускает их только через 10 минут после последней фразы. Поэтому сначала вся
  озвучка, потом пауза, потом Klein или ACE-Step. Внахлёст Klein рисовал по 2–4 минуты на кадр вместо ~50 секунд
  (проба 01.12.2026).
- **Stable Audio SFX** — около 1,6 ГБ, уживается с чем угодно.
- **Студия** гасит сервер drama-3 перед тяжёлым этапом, если голос не нужен и сервер никого не озвучивает.
- **Перед загрузкой новой модели** проверять `df -h /`.

<!-- catalog:start -->

Локальных моделей на диске: 17, вместе 62,3 ГБ (замер 02.12.2026).

## Голос

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [Fish Audio Drama 3 — GGUF Q2_K (эксперты 8 бит)](#drama-3) | Модель синтеза речи Fish Audio: клонирует голос по короткому образцу и слушается указаний подачи прямо в тексте — смех, вздох, шёпот, интонация. Оригинал — 35 млрд параметров (MoE, 3 млрд активных); у нас сжатая сборка GGUF, работает через audio.cpp. | Клон голоса автора: русский и английский закадр; голоса не автора — по образцам VoiceDesign | основная | 15,9 ГБ | [HF: fishaudio/drama-3](https://huggingface.co/fishaudio/drama-3) · [HF: Jmica/Drama-3-GGUF](https://huggingface.co/Jmica/Drama-3-GGUF) · [GitHub: 0xShug0/audio.cpp](https://github.com/0xShug0/audio.cpp) |
| [Chatterbox Multilingual (Resemble AI)](#chatterbox) | Многоязычная модель синтеза речи Resemble AI (0,5 млрд параметров), клонирует голос по образцу. | Запасной движок клона (только явной правкой рецепта) и судья похожести голоса ve.pt | запасная | 3,0 ГБ | [HF: ResembleAI/chatterbox](https://huggingface.co/ResembleAI/chatterbox) |
| [Qwen3-TTS 12Hz 1.7B Base](#qwen3-tts-base) | Модель синтеза речи Alibaba Qwen на 10 языках, включая русский; клонирует голос по образцу от 3 секунд. | Клоны голосов персонажей Промптозавра: Claude, Луна, гости, рассказчик, враги | в деле | 4,2 ГБ | [HF: Qwen/Qwen3-TTS-12Hz-1.7B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base) |
| [Qwen3-TTS 12Hz 1.7B VoiceDesign](#qwen3-tts-voicedesign) | Та же Qwen3-TTS, но голос не клонирует, а придумывает по текстовому описанию («низкий голос радиоведущего»). | Придуманные голоса по описанию: образцы для drama-3 и голоса врагов Промптозавра | в деле | 4,2 ГБ | [HF: Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign) |
| [Silero TTS v5 CIS base](#silero-tts) | Лёгкая модель синтеза речи Silero для русского и языков СНГ с готовыми дикторами, без клонирования; ударения ждёт расставленными в тексте. | Голоса персонажей игры anime | в деле | 92 МБ | [GitHub: snakers4/silero-models](https://github.com/snakers4/silero-models) |

## Ударения

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [silero-stress (ударения)](#silero-stress) | Маленькая модель Silero, расставляет ударения в русском тексте. | Ударения в русском тексте — последний шаг цепочки, после правок автора и словаря | основная | 51 МБ | [GitHub: snakers4/silero-stress](https://github.com/snakers4/silero-stress) |
| [russian_text_stresser (словарь ударений из Викисловаря)](#russian-text-stresser) | Словарь ударений из Викисловаря с грамматическим разбором: ставит ударения и «ё» в русском тексте. | Ударения и «ё» по словарю — шаг перед Silero | основная | 1,5 ГБ | [GitHub: Vuizur/add-stress-to-epub](https://github.com/Vuizur/add-stress-to-epub) |

## Распознавание речи

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [NVIDIA Parakeet TDT 0.6B v3 (int8 ONNX, sherpa-onnx)](#parakeet) | Модель распознавания речи NVIDIA (600 млн параметров, 25 европейских языков, язык определяет сама): текст с пунктуацией и временем каждого слова. | Распознавание речи: субтитры, монтажные листы по словам, проверка дублей клона, сверка готового микса | основная | 0,6 ГБ | [HF: nvidia/parakeet-tdt-0.6b-v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) · [HF: csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8](https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8) |

## Обработка звука

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [DPDFNet 48 кГц HR (ONNX)](#dpdfnet) | Шумодав реального времени от Ceva: отделяет речь от шума в одноканальной записи (развитие DeepFilterNet2). | Шумодав: отделяет голос от звука места в шумных живых клипах | в деле | 10 МБ | [HF: Ceva-IP/DPDFNet](https://huggingface.co/Ceva-IP/DPDFNet) · [GitHub: k2-fsa/sherpa-onnx/releases/tag/speech-enhancement-models](https://github.com/k2-fsa/sherpa-onnx/releases/tag/speech-enhancement-models) |
| [HTDemucs (Demucs v4)](#htdemucs) | Модель Meta для разделения музыки на дорожки: голос, барабаны, бас и остальное. | Разделение готового микса на голос и музыку с фоном | изредка | 82 МБ | [HF: adefossez/HTDemucs](https://huggingface.co/adefossez/HTDemucs) · [GitHub: facebookresearch/demucs](https://github.com/facebookresearch/demucs) |

## Картинки

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [FLUX.2 klein 4B (mflux, 8 бит)](#klein) | Модель картинок Black Forest Labs на 4 млрд параметров: рисует по описанию и правит картинку по опорным кадрам. У нас — 8-битная сборка mflux для Mac. | Фоны и предметы для роликов | основная | 8,0 ГБ | [HF: black-forest-labs/FLUX.2-klein-4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) · [HF: mflux-community/flux2-klein-4b-mflux-q8](https://huggingface.co/mflux-community/flux2-klein-4b-mflux-q8) · [GitHub: filipstrand/mflux](https://github.com/filipstrand/mflux) |
| [Codex — встроенная генерация картинок (gpt-image)](#codex-image) | Генератор картинок OpenAI (gpt-image), встроенный в Codex CLI; работает по подписке ChatGPT, без оплаты за картинку. | Позы и листы героев, предметы, обложки, правка по референсу | основная | облако | — |
| [OpenAI gpt-image-2.6-sunburst (API по ключу)](#openai-gpt-image) | Модель картинок OpenAI через платный API: рисует и правит картинки по описанию. | Запасной путь обложек S0-VIT; ИИ-реконструкции в тревеле | запасная | облако | — |

## Музыка и звуки

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [ACE-Step 1.5 turbo (MLX)](#ace-step) | Открытая модель генерации музыки: по текстовому описанию делает трек, в том числе с вокалом и текстом песни. По карточке модели музыку можно использовать коммерчески. | Музыка: подложки, темы, нарастания, дроны | основная | 9,4 ГБ | [HF: ACE-Music/Ace-Step1.5](https://huggingface.co/ACE-Music/Ace-Step1.5) |
| [Stable Audio 3 Small SFX (MLX)](#stable-audio-sfx) | Маленькая модель Stability AI из семейства Stable Audio 3, обученная на звуковых эффектах: делает звук нужной длины по описанию и умеет перегенерировать кусок. | Звуки и фоли: дождь, шаги, стуки, мотор, гром, свисты | основная | 1,8 ГБ | [HF: stabilityai/stable-audio-3-optimized](https://huggingface.co/stabilityai/stable-audio-3-optimized) · [GitHub: Stability-AI/stable-audio-3](https://github.com/Stability-AI/stable-audio-3) · [HF: stabilityai/stable-audio-3-optimized/blob/main/LICENSE_GEMMA.md](https://huggingface.co/stabilityai/stable-audio-3-optimized/blob/main/LICENSE_GEMMA.md) |

## Текст и агенты

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [Claude — Opus 5.5 и Fable 5.2 (Claude Code по подписке)](#claude) | Языковые модели Anthropic. В Claude Code работают агентами: читают и пишут файлы, запускают команды. | Агенты Студии и вкладок Projects Hub: этапы конвейеров, монтаж, код; тексты Промптозавра | основная | облако | — |
| [Codex CLI — gpt-6.2-astra, рассуждение xhigh (подписка ChatGPT)](#codex-text) | Языковая модель OpenAI в Codex CLI — агенте для кода и текстов, по подписке ChatGPT. | Сценарии роликов (закадр) всех каналов со сценариями | основная | облако | — |

## Прочее

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [Depth Anything V2 Small](#depth-anything-v2-small) | Модель оценки глубины: по одной фотографии строит карту, что ближе, а что дальше. | Карта глубины по референсу для 3D-модели из картинки | изредка | 92 МБ | [HF: depth-anything/Depth-Anything-V2-Small-hf](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf) |
| [Google FLAN-T5 base](#flan-t5-base) | Небольшая текстовая модель Google (≈250 млн параметров): T5, дообученная выполнять текстовые задания — перевести, пересказать, ответить. Часто служит «переводчиком» запроса внутри генераторов звука и картинок. | Неизвестно | в коде не найдена | 0,9 ГБ | [HF: google/flan-t5-base](https://huggingface.co/google/flan-t5-base) |

## Локальные LLM (LM Studio)

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [Qwythos 9B Claude-Mythos-5 1M (GGUF Q4_K_M + mmproj F16)](#qwythos-9b) | Модель Empero на основе Qwen3.5-9B, дообученная на рассуждениях Claude Mythos и Fable. | Локальная LLM в LM Studio | в коде не найдена | 6,1 ГБ | [HF: empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF) |
| [Gemma 4 E4B it (MLX, 4 бита)](#gemma-4-e4b) | Небольшая модель Google Gemma 4 (вариант E4B), сжатая до 4 бит под Apple Silicon: чат по тексту и картинкам. | Локальная LLM в LM Studio | в коде не найдена | 6,4 ГБ | [HF: lmstudio-community/gemma-4-E4B-it-MLX-4bit](https://huggingface.co/lmstudio-community/gemma-4-E4B-it-MLX-4bit) |

## На примете (не установлены)

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [Tencent AuK (речь: озвучка и правка записи)](#auk) | Модель Tencent (1,5 млрд параметров) для синтеза и правки речи по текстовым указаниям: озвучка, замена слова в записи, смена эмоции, шумодав, отделение голоса. | Озвучка по образцу и по описанию, правка готовой речи (заменить слово, вдох, эмоция, шёпот, темп), шумодав, отделение голоса | на примете | — | [HF: tencent/AuK](https://huggingface.co/tencent/AuK) · [HF: tencent/AuK-Flash](https://huggingface.co/tencent/AuK-Flash) · [HF: Qwen/Qwen2.5-Omni-3B](https://huggingface.co/Qwen/Qwen2.5-Omni-3B) · [GitHub: Tencent-Hunyuan/AuK](https://github.com/Tencent-Hunyuan/AuK) · [arXiv](https://arxiv.org/abs/2609.08936) |

## Выбывшие

| Модель | Что это | Для чего у нас | Статус | Размер | Ссылки |
|---|---|---|---|---|---|
| [Fish Audio S2-Pro (MLX, 8 бит)](#fish-s2-pro) | Предыдущая модель синтеза речи Fish Audio: 80+ языков, управление интонацией и эмоцией прямо в тексте. | Был клоном голоса до drama-3 | выбыла | — | [HF: fishaudio/s2-pro](https://huggingface.co/fishaudio/s2-pro) |
| [Coqui XTTS-v2](#xtts-v2) | Модель синтеза речи Coqui: клон голоса по 6-секундному образцу, 17 языков. | Проба клона голоса | выбыла | — | [HF: coqui/XTTS-v2](https://huggingface.co/coqui/XTTS-v2) |
| [Audio8-TTS-Realistic-Air](#audio8) | Компактная модель синтеза речи Edge0 (0,6 млрд параметров) с клонированием голоса. | Проба клона голоса | выбыла | — | [HF: Edge0/Audio8-TTS-Realistic-Air](https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air) |
| [Qwen3-TTS 12Hz 1.7B CustomVoice](#qwen3-tts-customvoice) | Вариант Qwen3-TTS с 9 готовыми голосами, подачей которых управляют текстовыми указаниями. | Проба готовых голосов | выбыла | — | [HF: Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice) |

## Заметки по моделям

<a id="drama-3"></a>
### Fish Audio Drama 3 — GGUF Q2_K (эксперты 8 бит)

- **Что это:** Модель синтеза речи Fish Audio: клонирует голос по короткому образцу и слушается указаний подачи прямо в тексте — смех, вздох, шёпот, интонация. Оригинал — 35 млрд параметров (MoE, 3 млрд активных); у нас сжатая сборка GGUF, работает через audio.cpp.
- **Для чего у нас:** Клон голоса автора: русский и английский закадр; голоса не автора — по образцам VoiceDesign
- **Кто берёт:** тревел, «Нейрослоп», Ordinary Traps (stickman), source-to-video, Промптозавр, чат: bin/drama-tts
- **Где:** `~/Projects/YT/tts-models/drama-3-gguf`
- **Лицензия:** [Fish Audio Community License 1.0](https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE)
- **Запуск:** `~/Projects/YT/tts-models/bin/drama-tts --text "…" --out x.wav --ref <образец.wav> --seed N`
- **Память:** 14–17 ГБ из 24; выгружается после 10 мин простоя
- **Скорость:** ≈17 с на фразу (проба 01.12.2026: 39 фраз за ~11 мин)
- **Подробнее:** `~/Projects/YT/tts-models/README.md`
- Слепое сравнение 09.11.2026, второй раунд — 1-е место: «очень похоже на меня и по интонации и по тембру» (tts-models/lab/2026-11-09-tts-compare).
- Единственный из пяти проверенных движков, который отыгрывает ремарки [laugh] [sigh] [breath] [whisper] (whispering), а не читает их вслух (вслепую, 23.11.2026).
- Знаки ударения перед озвучкой снимаются: без них 1 ошибка из 18, со знаками 4 (09.11.2026).
- Английский закадр: русский образец автора даёт почти чистое произношение, английский — акцент (вслепую, 16.11.2026).
- При нехватке памяти отвечает HTTP 503 busy_timeout — ставить фразы в очередь с паузой, общий сервер не перезапускать.
- Лицензия: файл LICENSE — Community 1.0 (коммерческое использование при годовой выручке меньше 500 000 $, клон чужого голоса — только с согласия); метка на странице модели — research. Сборка GGUF — от Jmica.
- Сервер — audio.cpp, собран из ветки drama-3-native под Metal (~/Projects/YT/tts-models/audiocpp).

<a id="chatterbox"></a>
### Chatterbox Multilingual (Resemble AI)

- **Что это:** Многоязычная модель синтеза речи Resemble AI (0,5 млрд параметров), клонирует голос по образцу.
- **Для чего у нас:** Запасной движок клона (только явной правкой рецепта) и судья похожести голоса ve.pt
- **Кто берёт:** рецепт клона tts-models/voice (clone.engine "chatterbox"), оценка похожести в пробах
- **Где:** `~/Projects/YT/tts-models/chatterbox`
- **Лицензия:** [MIT](https://huggingface.co/ResembleAI/chatterbox)
- **Запуск:** `окружение ~/Projects/YT/tts-models/cbenv`
- **Подробнее:** `~/Projects/YT/tts-models/README.md`
- Слепо 09.11.2026 — 4-е место из 6: «слишком ровная интонация и какие-то помехи».
- Короткие английские фразы дописывает мусором в конце («Just one. Just…») — нужны пересдачи и обрезка (16.11.2026).
- Ремарки [laugh] и т. п. читает вслух.
- Похожесть по ve.pt у всех вариантов 0,77–0,83 — это шум, не довод (16.11.2026).
- Для китайского текста тянет spacy_pkuseg: его модель spacy_ontonotes (90 МБ) лежит в ~/.pkuseg.

<a id="qwen3-tts-base"></a>
### Qwen3-TTS 12Hz 1.7B Base

- **Что это:** Модель синтеза речи Alibaba Qwen на 10 языках, включая русский; клонирует голос по образцу от 3 секунд.
- **Для чего у нас:** Клоны голосов персонажей Промптозавра: Claude, Луна, гости, рассказчик, враги
- **Кто берёт:** Промптозавр (tools/pz/qwen_say.py)
- **Где:** `~/Projects/YT/tts-models/qwen3-tts-1.7b-base`
- **Лицензия:** [Apache-2.0](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base)
- **Запуск:** `~/Projects/YT/tts-models/qwenenv/bin/python tools/pz/qwen_say.py IN_JSON OUT_DIR (из папки Промптозавра)`
- **Память:** одна загрузка на серию; модель уходит из памяти с концом процесса
- **Подробнее:** `~/Projects/YT/promptozavr/tools/pz/qwen_say.py`
- Слепо 09.11.2026: первый раунд — 1-е место («идеально»), второй — 2-е после drama-3 («будто не хватило интонаций, слишком ровно»).
- Плохо ставит русские ударения: вслепую 0 из 12, с апострофом 5 из 12; drama-3 на том же образце — 9 из 12 без знаков (25.11.2026).
- Знак ударения U+0301 читает как «ю» («Луюна») — знаки снимать (qwen_text).
- Ремарки читает вслух.

<a id="qwen3-tts-voicedesign"></a>
### Qwen3-TTS 12Hz 1.7B VoiceDesign

- **Что это:** Та же Qwen3-TTS, но голос не клонирует, а придумывает по текстовому описанию («низкий голос радиоведущего»).
- **Для чего у нас:** Придуманные голоса по описанию: образцы для drama-3 и голоса врагов Промптозавра
- **Кто берёт:** Ordinary Traps (диктор bright), проба «выживание» (deep), Промптозавр (enemy_voice)
- **Где:** `~/Projects/YT/tts-models/qwen3-tts-1.7b-voicedesign`
- **Лицензия:** [Apache-2.0](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign)
- **Запуск:** `окружение ~/Projects/YT/tts-models/qwenenv; готовые образцы — ~/Projects/YT/tts-models/voices/designed`
- **Подробнее:** `~/Projects/YT/tts-models/voices/README.md`
- Готовые английские образцы: bright, british, deep, elder, radio, warm. bright — диктор Ordinary Traps, женские — для персонажей.
- Подача задаётся словами в instruct («говорит шёпотом»), но голос придуманный, это не клон.

<a id="silero-tts"></a>
### Silero TTS v5 CIS base

- **Что это:** Лёгкая модель синтеза речи Silero для русского и языков СНГ с готовыми дикторами, без клонирования; ударения ждёт расставленными в тексте.
- **Для чего у нас:** Голоса персонажей игры anime
- **Кто берёт:** игра anime
- **Где:** `~/Projects/YT/tts-models/silero/v5_cis_base.pt`
- **Лицензия:** [CC BY-NC-SA 4.0 (репозиторий silero-models)](https://github.com/snakers4/silero-models/blob/master/LICENSE)
- **Подробнее:** `~/Projects/YT/tts-models/README.md`
- Ремарки читает вслух (23.11.2026).

<a id="silero-stress"></a>
### silero-stress (ударения)

- **Что это:** Маленькая модель Silero, расставляет ударения в русском тексте.
- **Для чего у нас:** Ударения в русском тексте — последний шаг цепочки, после правок автора и словаря
- **Кто берёт:** все каналы с русским клоном через tts-models/stress
- **Где:** `~/Projects/YT/tts-models/cbenv/lib/python3.11/site-packages/silero_stress/data/accentor.pt`
- **Лицензия:** [MIT](https://github.com/snakers4/silero-stress)
- **Запуск:** `~/Projects/YT/tts-models/stress/stress_silero.py (окружение cbenv)`
- **Подробнее:** `~/Projects/YT/tts-models/README.md`
- Порядок ударений: pronunciation.json автора → ручные U+0301 → словарь russian_text_stresser → Silero.

<a id="russian-text-stresser"></a>
### russian_text_stresser (словарь ударений из Викисловаря)

- **Что это:** Словарь ударений из Викисловаря с грамматическим разбором: ставит ударения и «ё» в русском тексте.
- **Для чего у нас:** Ударения и «ё» по словарю — шаг перед Silero
- **Кто берёт:** tts-models/stress/stress_all.py
- **Где:** `~/Projects/YT/tts-models/stresser`
- **Лицензия:** [AGPL-3.0 (репозиторий add-stress-to-epub)](https://github.com/Vuizur/add-stress-to-epub)
- **Запуск:** `окружение ~/Projects/YT/tts-models/rtsenv, cwd ~/Projects/YT/tts-models/stresser/data`
- **Подробнее:** `~/Projects/YT/tts-models/README.md`
- Правки автора — только в ~/Projects/YT/tts-models/pronunciation.json, их читают все проекты.

<a id="parakeet"></a>
### NVIDIA Parakeet TDT 0.6B v3 (int8 ONNX, sherpa-onnx)

- **Что это:** Модель распознавания речи NVIDIA (600 млн параметров, 25 европейских языков, язык определяет сама): текст с пунктуацией и временем каждого слова.
- **Для чего у нас:** Распознавание речи: субтитры, монтажные листы по словам, проверка дублей клона, сверка готового микса
- **Кто берёт:** тревел, S0-VIT, «Нейрослоп», Ordinary Traps, игра anime, source-to-video, навыки travel-episode, youtube-video, neuroslop-episode
- **Где:** `~/Projects/YT/tts-models/parakeet-tdt-0.6b-v3`
- **Лицензия:** [CC-BY-4.0](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
- **Запуск:** `~/Projects/YT/tts-models/asr/parakeet.py (Python 3.9+, подгружать importlib)`
- **Подробнее:** `~/Projects/YT/tts-models/README.md`
- Числа пишет цифрами («27», «1998»): сверка с текстом, где числа словами, даёт ложные провалы (проба 01.12.2026).
- Весь трек одним куском распознаёт нестабильно — резать окнами по ~30 с.
- «с ноготь» не распознал ни в одном из 6 дублей — такую фразу переписывать.
- Копия модели из приложения OpenWhispr (~/.cache/openwhispr) — набор держит свою.

<a id="dpdfnet"></a>
### DPDFNet 48 кГц HR (ONNX)

- **Что это:** Шумодав реального времени от Ceva: отделяет речь от шума в одноканальной записи (развитие DeepFilterNet2).
- **Для чего у нас:** Шумодав: отделяет голос от звука места в шумных живых клипах
- **Кто берёт:** тревел (tools/tv/denoise.py)
- **Где:** `~/Projects/YT/tts-models/dpdfnet`
- **Лицензия:** [Apache-2.0 (карточка Ceva-IP/DPDFNet)](https://huggingface.co/Ceva-IP/DPDFNet)
- **Запуск:** `~/Projects/YT/tts-models/denoise/dpdfnet.py`
- **Подробнее:** `~/Projects/YT/tts-models/README.md`
- Звук места подмешивается обратно на −12 дБ — принято автором на слух (11.11.2026).
- Клип считается шумным, если голос громче звука места меньше чем на 12 дБ.

<a id="htdemucs"></a>
### HTDemucs (Demucs v4)

- **Что это:** Модель Meta для разделения музыки на дорожки: голос, барабаны, бас и остальное.
- **Для чего у нас:** Разделение готового микса на голос и музыку с фоном
- **Кто берёт:** проба дубляжа ep04 (tts-models/lab/2026-11-09-dub-ep04)
- **Где:** `~/.cache/huggingface/hub/models--adefossez--HTDemucs`
- **Лицензия:** [MIT (facebookresearch/demucs)](https://github.com/facebookresearch/demucs)
- **Запуск:** `окружение ~/Projects/YT/tts-models/demucsenv`
- Тревел, английская версия: сохранять уличный фон под английской речью через Demucs автор не стал (22.10.2026).

<a id="klein"></a>
### FLUX.2 klein 4B (mflux, 8 бит)

- **Что это:** Модель картинок Black Forest Labs на 4 млрд параметров: рисует по описанию и правит картинку по опорным кадрам. У нас — 8-битная сборка mflux для Mac.
- **Для чего у нас:** Фоны и предметы для роликов
- **Кто берёт:** Ordinary Traps (bg, prop), «Нейрослоп» (паук в машине), проба «выживание»
- **Где:** `~/.cache/huggingface/hub/models--mflux-community--flux2-klein-4b-mflux-q8`
- **Лицензия:** [Apache-2.0](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
- **Запуск:** `окружение ~/Projects/YT/image-models/mfluxenv; пакетно — Python API mflux (образец: neiroslop/spider-video-fable-5-2/project_spider_in_car/scripts/klein_batch.py)`
- **Скорость:** 1536×864, 4 шага: 45–70 с на кадр; правка с опорным кадром ~80 с
- Людей и героя рисует с дефектами: в пробе 01.12.2026 у 5 из 10 кадров с героем — третья нога, лишний нос, фонарь из воротника, джинсы вместо ног-палочек. Автор: «подходит для фона». Героя ставить отдельным слоем.
- Игнорирует запреты: «no leaves», «no other cars», «light off», «exactly one figure» — каждый кадр смотреть глазами.
- Правка (edit) надёжно даёт второе состояние того же кадра (8 из 8), но меняет тон всего кадра — брать только область отличий.
- Если файл уже есть, пишет <id>_1.png рядом — старый убирать заранее.
- Не запускать вместе с drama-3: внахлёст рисовал 2–4 мин на кадр (01.12.2026).

<a id="codex-image"></a>
### Codex — встроенная генерация картинок (gpt-image)

- **Что это:** Генератор картинок OpenAI (gpt-image), встроенный в Codex CLI; работает по подписке ChatGPT, без оплаты за картинку.
- **Для чего у нас:** Позы и листы героев, предметы, обложки, правка по референсу
- **Кто берёт:** Ordinary Traps (лист героя, позы), S0-VIT (обложки, основной путь), навыки codex-image, character-sheet-pipeline
- **Где:** облако
- **Лицензия:** подписка ChatGPT
- **Запуск:** `навык codex-image`
- **Скорость:** в окне 01.12.2026 позы шли примерно по одной за 45 с
- **Подробнее:** `~/.claude/skills/codex-image/SKILL.md`
- За окно лимита 01.12.2026 (~18:00–22:20) вышло 28 картинок вместе с текстовыми заданиями — одно наблюдение, не норма.
- Лимит в 5 часов общий со сценариями Codex.
- Модель картинок выбрать нельзя: --model меняет только текстовую.
- codex exec без «< /dev/null» зависает на «Reading additional input from stdin».

<a id="openai-gpt-image"></a>
### OpenAI gpt-image-2.6-sunburst (API по ключу)

- **Что это:** Модель картинок OpenAI через платный API: рисует и правит картинки по описанию.
- **Для чего у нас:** Запасной путь обложек S0-VIT; ИИ-реконструкции в тревеле
- **Кто берёт:** S0-VIT (sv/covers.py --openai-model), тревел (channel.json: openai_image_model)
- **Где:** облако
- **Лицензия:** платно, по токенам
- Платный ключ не тратить, пока работает Codex (навык codex-image).

<a id="ace-step"></a>
### ACE-Step 1.5 turbo (MLX)

- **Что это:** Открытая модель генерации музыки: по текстовому описанию делает трек, в том числе с вокалом и текстом песни. По карточке модели музыку можно использовать коммерчески.
- **Для чего у нас:** Музыка: подложки, темы, нарастания, дроны
- **Кто берёт:** тревел, «Нейрослоп», S0-VIT, Ordinary Traps, Промптозавр
- **Где:** `~/Projects/YT/music-models/ACE-Step-1.5/checkpoints`
- **Лицензия:** [MIT](https://huggingface.co/ACE-Music/Ace-Step1.5)
- **Запуск:** `cd ~/Projects/YT/music-models && ACE-Step-1.5/.venv/bin/python gen.py --caption "…" --sec 60 --seed 7 --out out/x.flac`
- **Подробнее:** `~/Projects/YT/music-models/README.md`
- Только музыка: на «rain», «skittering» отвечает перкуссией с высотой тона (22.11.2026).
- «no drums, no rhythm» игнорирует примерно в 2 случаях из 3 — помогает описание «sustained tremolo strings, cello drone».
- Без ушей проверять спектрограммой: вертикальные линии — ритм, горизонтальные — тянущиеся тоны.
- В checkpoints: turbo-модель 4,5 ГБ, LM 1.7B 3,5 ГБ, Qwen3-Embedding-0.6B 1,1 ГБ, VAE 0,3 ГБ.

<a id="stable-audio-sfx"></a>
### Stable Audio 3 Small SFX (MLX)

- **Что это:** Маленькая модель Stability AI из семейства Stable Audio 3, обученная на звуковых эффектах: делает звук нужной длины по описанию и умеет перегенерировать кусок.
- **Для чего у нас:** Звуки и фоли: дождь, шаги, стуки, мотор, гром, свисты
- **Кто берёт:** Ordinary Traps, проба «выживание», любой канал через sfx.py
- **Где:** `~/.cache/huggingface/hub/models--stabilityai--stable-audio-3-optimized`
- **Лицензия:** [Stability AI Community License (+ Gemma Terms of Use — для t5gemma)](https://huggingface.co/stabilityai/stable-audio-3-optimized/blob/main/LICENSE.md)
- **Запуск:** `python3 ~/Projects/YT/music-models/sfx.py --prompt "…" --sec 8 --out x.wav  (пакетно: --jobs jobs.json)`
- **Память:** ≈1,6 ГБ
- **Скорость:** 8 с звука ≈ 1 с
- **Подробнее:** `~/Projects/YT/music-models/README.md`
- Свисты по умолчанию гудят (93–96 % энергии ниже 150 Гц) — рабочий рецепт в music-models/README.
- Отбор дублей без ушей: sfx.py --takes N --for РОЛЬ (клиппинг, гул, шип).
- Лицензия весов — бесплатно, пока годовая выручка меньше 1 млн $ (music-models/README).

<a id="claude"></a>
### Claude — Opus 5.5 и Fable 5.2 (Claude Code по подписке)

- **Что это:** Языковые модели Anthropic. В Claude Code работают агентами: читают и пишут файлы, запускают команды.
- **Для чего у нас:** Агенты Студии и вкладок Projects Hub: этапы конвейеров, монтаж, код; тексты Промптозавра
- **Кто берёт:** Студия, Projects Hub, Промптозавр (daily: claude-opus-5-5 из channel.json; pz/fable.py по умолчанию claude-fable-5-2)
- **Где:** облако
- **Лицензия:** подписка Claude
- **Запуск:** `claude -p … (тихий запуск — алмаз claude-headless-quiet-run)`
- Закадровые сценарии роликов пишет не Claude, а Codex — решение автора 24.11.2026.

<a id="codex-text"></a>
### Codex CLI — gpt-6.2-astra, рассуждение xhigh (подписка ChatGPT)

- **Что это:** Языковая модель OpenAI в Codex CLI — агенте для кода и текстов, по подписке ChatGPT.
- **Для чего у нас:** Сценарии роликов (закадр) всех каналов со сценариями
- **Кто берёт:** все каналы со сценариями, картинки — см. Codex gpt-image
- **Где:** облако
- **Лицензия:** подписка ChatGPT
- **Запуск:** `codex exec … < /dev/null`
- Решение автора 24.11.2026: сценарии Codex — «по-человечески и менее заумно».
- Модель и уровень рассуждения — по умолчанию из ~/.codex/config.toml; конвейеры свою модель не передают (02.12.2026).

<a id="depth-anything-v2-small"></a>
### Depth Anything V2 Small

- **Что это:** Модель оценки глубины: по одной фотографии строит карту, что ближе, а что дальше.
- **Для чего у нас:** Карта глубины по референсу для 3D-модели из картинки
- **Кто берёт:** навык img2threejs (integrations/vision/reference_vision.py)
- **Где:** `~/.cache/huggingface/hub/models--depth-anything--Depth-Anything-V2-Small-hf`
- **Лицензия:** [Apache-2.0](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)

<a id="flan-t5-base"></a>
### Google FLAN-T5 base

- **Что это:** Небольшая текстовая модель Google (≈250 млн параметров): T5, дообученная выполнять текстовые задания — перевести, пересказать, ответить. Часто служит «переводчиком» запроса внутри генераторов звука и картинок.
- **Для чего у нас:** Неизвестно
- **Где:** `~/.cache/huggingface/hub/models--google--flan-t5-base`
- **Лицензия:** [Apache-2.0](https://huggingface.co/google/flan-t5-base)
- Ни проекты, ни навыки её не вызывают: поиск 02.12.2026 по ~/Projects, ~/.claude/skills и коду ACE-Step и Stable Audio. Удалять — только по решению автора.

<a id="qwythos-9b"></a>
### Qwythos 9B Claude-Mythos-5 1M (GGUF Q4_K_M + mmproj F16)

- **Что это:** Модель Empero на основе Qwen3.5-9B, дообученная на рассуждениях Claude Mythos и Fable.
- **Для чего у нас:** Локальная LLM в LM Studio
- **Где:** `~/.lmstudio/models/empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF`
- **Лицензия:** [Apache-2.0 (метка карточки)](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M-GGUF)
- **Запуск:** `LM Studio`
- Ни проекты, ни навыки её не вызывают (поиск 02.12.2026); Projects Hub только считает место под ~/.lmstudio/models.

<a id="gemma-4-e4b"></a>
### Gemma 4 E4B it (MLX, 4 бита)

- **Что это:** Небольшая модель Google Gemma 4 (вариант E4B), сжатая до 4 бит под Apple Silicon: чат по тексту и картинкам.
- **Для чего у нас:** Локальная LLM в LM Studio
- **Где:** `~/.lmstudio/models/lmstudio-community/gemma-4-E4B-it-MLX-4bit`
- **Лицензия:** [Apache-2.0 (метка карточки)](https://huggingface.co/lmstudio-community/gemma-4-E4B-it-MLX-4bit)
- **Запуск:** `LM Studio`
- Ни проекты, ни навыки её не вызывают (поиск 02.12.2026); Projects Hub только считает место под ~/.lmstudio/models.

<a id="auk"></a>
### Tencent AuK (речь: озвучка и правка записи)

- **Что это:** Модель Tencent (1,5 млрд параметров) для синтеза и правки речи по текстовым указаниям: озвучка, замена слова в записи, смена эмоции, шумодав, отделение голоса.
- **Для чего у нас:** Озвучка по образцу и по описанию, правка готовой речи (заменить слово, вдох, эмоция, шёпот, темп), шумодав, отделение голоса
- **Лицензия:** [MIT; обязательный кодировщик Qwen2.5-Omni-3B — Qwen Research License](https://huggingface.co/tencent/AuK)
- **Память:** на 24 ГБ — только --bits 8 --sequential (~6 ГБ по README); без сжатия 24 ГБ
- **Скорость:** базовая ~6 с работы на 1 с речи, Flash 0,6–1,8 (M4 Pro, README)
- Не установлена: автор отложил пробу 02.12.2026.
- Языки — только китайский и английский (статья); русского нет. Звуков и музыки не делает — только речь.
- Загрузка ~19 ГБ (AuK 6,8 + Qwen2.5-Omni-3B 12); на Mac — ветка feat/mlx-apple-silicon, перегонка в MLX до ~35 ГБ на диске, в итоге ~8,5 ГБ.
- Prompt Enhancer и облачное распознавание отправляют данные наружу — не включать.

<a id="fish-s2-pro"></a>
### Fish Audio S2-Pro (MLX, 8 бит)

- **Что это:** Предыдущая модель синтеза речи Fish Audio: 80+ языков, управление интонацией и эмоцией прямо в тексте.
- **Для чего у нас:** Был клоном голоса до drama-3
- **Лицензия:** [Fish Audio Research License (метка карточки)](https://huggingface.co/fishaudio/s2-pro)
- **Подробнее:** `~/Projects/YT/studio/docs/2026-11-09-studio-part5-drama3-voice-design.md`
- Заменён drama-3 09.11.2026, веса удалены; алмаз fish-expressive-voice-workflow устарел.
- Слепо 09.11.2026: первый раунд — 2-е место («почти нет пауз»), второй — 3-е («вообще плохой вариант»).

<a id="xtts-v2"></a>
### Coqui XTTS-v2

- **Что это:** Модель синтеза речи Coqui: клон голоса по 6-секундному образцу, 17 языков.
- **Для чего у нас:** Проба клона голоса
- **Лицензия:** [Coqui Public Model License](https://huggingface.co/coqui/XTTS-v2)
- Слепо 09.11.2026 — 6-е из 6: «Голос вообще не мой». Весов на диске нет.

<a id="audio8"></a>
### Audio8-TTS-Realistic-Air

- **Что это:** Компактная модель синтеза речи Edge0 (0,6 млрд параметров) с клонированием голоса.
- **Для чего у нас:** Проба клона голоса
- **Лицензия:** [Apache-2.0](https://huggingface.co/Edge0/Audio8-TTS-Realistic-Air)
- Слепо 09.11.2026 — 3-е из 6: «не нравится восходящая интонация на всей длине. В остальном отлично». Весов на диске нет.

<a id="qwen3-tts-customvoice"></a>
### Qwen3-TTS 12Hz 1.7B CustomVoice

- **Что это:** Вариант Qwen3-TTS с 9 готовыми голосами, подачей которых управляют текстовыми указаниями.
- **Для чего у нас:** Проба готовых голосов
- **Лицензия:** [Apache-2.0](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice)
- Слепо 09.11.2026 — 5-е из 6: «слишком медленно. Голос не мой, но интонации отличные» (и «туконы» вместо «токенов»). Весов на диске нет.

<!-- catalog:end -->

## Вне каталога

- **OpenWhispr** (приложение для диктовки) держит свои модели в `~/.cache/openwhispr`: Parakeet и all-MiniLM-L6-v2.
- **`~/.pkuseg`** (90 МБ) — модель китайской сегментации, её подтягивает Chatterbox.
- **Размеры в таблице — только веса.** Окружения Python и сервер audio.cpp не считаются: только в наборах голоса и картинок это около 5 ГБ, плюс окружения ACE-Step и Stable Audio.
