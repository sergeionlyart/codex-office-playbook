# Archive Manifest

## Назначение

Этот manifest описывает, из каких публично пригодных материалов собран репозиторий `codex-office-playbook` и как они были разложены по новой структуре.

## Источники экспортного комплекта

- `codex_office_starter_kit.zip` — исходный starter kit с `.agents/`, `.codex/`, `scripts/`, `tests/` и базовой документацией.
- `codex_office_article_ru.md` и `codex_office_article_ru.docx` — статья о подходе и составе комплекта.
- `codex_office_start_message_ru.md` — стартовое сообщение для интеграции starter kit в другой проект.
- `codex_office_usage_ru.md` — исходный usage guide, переработанный в `docs/getting-started.md`.

## Карта раскладки

- `AGENTS.md` — в корень.
- `.agents/` — в корень как project skills layer.
- `.codex/` — в корень как Codex policy/config layer.
- `scripts/` — в корень без смешивания с внутренним рабочим репозиторием.
- `tests/` — в корень рядом со `scripts/`.
- `templates/` — выделены из исходного предметного слоя в отдельную публичную директорию.
- `examples/workflows/` — выделены из исходных workflow-карт как reusable examples.
- `docs/office/` — роли и reference-материалы предметного слоя.
- `docs/article/` — статья в `.md` и `.docx`.
- `docs/start-prompts/initial-codex-message.md` — канонический стартовый prompt.
- `docs/getting-started.md` — публичный quickstart для нового пользователя.
- `docs/public-release-notes.md` — заметки к первой публичной публикации.

## Осознанно исключено

- секреты, токены и API keys;
- приватные URL и внутренние service endpoints;
- абсолютные локальные пути;
- персональные данные;
- внутренние рабочие артефакты текущего локального репозитория;
- привязка текущего рабочего Git-контекста к внешнему публичному remote.
