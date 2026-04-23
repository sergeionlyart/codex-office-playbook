# Contributing

Этот репозиторий лучше поддерживать маленькими, понятными и проверяемыми изменениями.

## Базовые правила

- Не смешивайте в одном изменении несколько несвязанных тем.
- Держите starter kit публичным: без секретов, токенов, приватных URL и локальных абсолютных путей.
- Если меняете поведение скрипта, обновляйте тесты и документацию в том же изменении.
- Если добавляете новый skill, script, template или agent role, обновляйте реестры.

## Локальная проверка перед коммитом

```bash
python scripts/update_project_indexes.py
python scripts/file_inventory.py --root . --output docs/REPO-INVENTORY.md --format md --max-depth 4
ruff check .
pytest
python scripts/safe_publish_check.py .
```

## Что именно стоит обновлять

- `AGENTS.md` — если меняются общие правила работы.
- `.agents/skills/` — если появляется новый reusable workflow.
- `.codex/` — если меняются agent roles или project config.
- `templates/` — если вы уточняете reusable документы.
- `examples/` — если хотите показать новый образец workflow.
- `docs/HANDOFF.md` — если меняется рекомендованный next step для нового пользователя.

## Стиль изменений

- Python: PEP 8, type hints, маленькие функции, без скрытой магии.
- Документация: коротко, предметно, без marketing copy.
- Структура: сначала минимально достаточный diff, потом расширение только при явной пользе.
