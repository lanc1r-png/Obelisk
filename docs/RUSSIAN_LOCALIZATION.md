# Obelisk RU — план и журнал локализации

## 2026-12-15 — аудит

Цель: добавить русский язык, сохранить восемь существующих языков, дизайн и функциональность. Целевая машина: Apple Silicon M5, macOS 27, 16 ГБ RAM. Не менять Wine, D3DMetal, DXMT и игровые данные ради перевода.

### Проверенные компоненты
- `apps/macos/Obelisk/Resources/Localizable.xcstrings`: 1099 ключей, 15 записей с plural variations; исходный язык en; de, en, es, fr, it, ja, pt-BR, zh-Hans.
- `App/L10n.swift`: обнаружение языков из Bundle, региональные варианты, английский fallback, AppleLanguages, локализация сообщений Rust. Выбор языка действует после перезапуска. GameLocale передаёт LANG играм.
- `scripts/verify-localization.py`: проверяет полноту языков, placeholders, ссылки на ключи и литералы UI. Добавить ru и проверку one/few/many/other.
- `ObeliskTests/LocalizationTests.swift`: обновить ожидаемый список языков, проверить ru-RU, plural 0/1/2/5/11/21/22, параметры и сообщения Rust. Проверить ресурс Flag-ru (в дереве не обнаружен).
- `apps/macos/project.yml`: macOS 26.4, Swift 6, XcodeGen >= 2.46, Sparkle 2.10.0, сборка Rust и native Steam helper.
- `App/AppUpdates.swift`: Debug не запускает updater; Release запускает. Официальное обновление может заменить форк. Перед релизом определить отдельную политику обновления приложения, сохранив обновления Voile.

## План
1. [x] Проверка доступа и структуры.
2. [x] Аудит каталога, механизма локализации и основных скриптов.
3. [ ] Проверка локальной исходной Debug-сборки.
4. [ ] Перевод 1099 ключей по тематическим группам, без изменения исходных ключей и существующих переводов; сохранить placeholders, переносы, технические названия.
5. [ ] Добавить ресурс флага, проверки и тесты русского языка; использовать существующий переключатель.
6. [ ] Запустить проверку локализации, тесты и сборку; проверить интерфейс на macOS.
7. [ ] Определить безопасную политику обновления форка и сборку релизов.
8. [ ] Проверить запуск игр и синхронизацию upstream.

Статус: исходный код приложения не изменён; сборка и тесты не запускались. Не считать перевод завершённым до проверки всех ключей и сборки. Не публиковать секреты или ключи подписи. Документацию upstream не заменять.

## Progress — 2026-12-15

- Original app built and launched successfully on the user's Mac (user-reported); Rust and Protobuf setup issues resolved.
- Russian fragments: settings (65), library/home/game (104), stores/accounts (80). Total: 249 of 1099 keys.
- Added `localization/ru/stores-accounts.json`; format placeholders and overlap checked.
- Next: audit related model keys, then downloads and installation.
- Catalog integration, full validation and visual testing remain pending.

### Downloads and store model messages

- Added `downloads-installation.json` (89 keys), including transfers, queue, cloud saves and disk errors; two plural entries have all four Russian categories.
- Added `stores-model.json` (67 keys), including authentication, Keychain and store errors.
- Checked format placeholders and overlap with earlier fragments. Total: 405/1099 keys (36.9%).
- Next: graphics and game launch. Full catalog integration and runtime testing pending.

### Graphics and launch settings

- Added `graphics-launch.json` (62 keys): launch settings, graphics backends, MetalFX, FPS limits, Rosetta and Voile.
- Added `added-programs.json` (40 keys): third-party programs, installers and removal warnings, including Russian plural forms.
- Checked format placeholders and overlap with earlier fragments. Total: 507/1099 keys (46.1%).
- Next: remaining interface, including games-folder dialogs, friends, chat, overlay and support. Full integration and runtime testing pending.

### Remaining interface

- Added `social-common.json` (86 keys): friends, chat, search, filters and common controls.
- Added `overlay-support-storage.json` (77 keys): overlay, invitations, purchase authorization, reports, support and disk dialogs.
- Checked format placeholders, Russian plural categories and overlap. Total: 670/1099 keys. Remaining UI keys: 0.
- Next: remaining model and backend messages, followed by catalog integration and full validation.

### Backend translation — part 1

- Added `backend-epic.json` (49 keys) and `backend-gog-xbox.json` (75 keys).
- Checked format placeholders and overlap with previous fragments. Total: 794/1099 keys (72.2%).
- Remaining: Steam backend and other model/backend/app keys (305 keys). Full integration and runtime testing pending.

### Steam backend — parts 1 and 2

- Added `backend-steam-1.json` (65 keys) and `backend-steam-2.json` (60 keys).
- Translated authentication, runtime, installation, CM protocol and content delivery messages. Checked format placeholders and overlap.
- Total: 919/1099 keys (83.6%). Remaining Steam keys: 93; other keys: 87. Integration and runtime testing pending.

### Translation coverage complete

- Added `backend-steam-3.json` (93 keys) and `system-model.json` (87 keys).
- Read back all 15 fragments: 1099/1099 unique keys; missing 0, duplicates 0, unknown 0.
- Next: merge catalog, register Russian language, update validation and tests. Runtime and visual testing remain pending.

### Catalog integration and static review

- Added merge script and integrated all 1099 Russian entries, including 15 plural records.
- Compared the integrated catalog with commit 1121826691f0fd05280666d9469d818f52445eef after removing only ru: parsed catalogs are identical. Russian placeholder checks passed.
- Added Flag-ru asset, updated localization verifier and Swift tests. Existing automatic language discovery is retained.
- Next: run both Python checks, regenerate Xcode project, build and run LocalizationTests on macOS. No macOS build or runtime tests have been executed in this session.
