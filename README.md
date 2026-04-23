# Codex Office Playbook

Публичный starter kit для тех, кто хочет построить аккуратный офисный workflow вокруг Codex, а не держать всё в одном giant prompt.

Репозиторий помогает быстро собрать переносимый контур для:
- intake и brief;
- документов и handoff;
- повторяемых office-скриптов;
- планирования automation и интеграций;
- безопасной публикации во внешний Git-репозиторий.

## Что это такое

Это не production-ready система и не готовый набор интеграций с живыми сервисами.  
Это стартовый каркас, который даёт:
- правила работы в `AGENTS.md`;
- проектные skills в `.agents/`;
- проектную конфигурацию Codex в `.codex/`;
- детерминированные утилиты в `scripts/`;
- адаптируемые шаблоны в `templates/`;
- примеры workflow в `examples/`;
- навигацию и сопроводительную документацию в `docs/`.

## Что входит в starter kit

- `AGENTS.md` — верхнеуровневые инструкции для человека и агента.
- `.agents/skills/` — reusable skills для office intake, document work, automation design и publish safety.
- `.codex/` — project-scoped config, agent roles и publish rules.
- `scripts/` — небольшие CLI-утилиты для scaffold, инвентаризации и безопасной публикации.
- `templates/` — brief, handoff, meeting, document packet и automation templates.
- `examples/` — примеры workflow-карт, от которых можно стартовать.
- `docs/` — getting started, release notes, article, manifest, office reference layer и реестры.
- `automations/`, `integrations/`, `deliverables/`, `workspace/` — пустые рабочие зоны, которые можно задействовать по мере адаптации.

## Как использовать ключевые части

- `AGENTS.md`: зафиксируйте базовые правила мышления, scope discipline и publish safety.
- `.agents/`: держите здесь узкие skills под повторяемые интеллектуальные задачи.
- `.codex/`: настраивайте роли, sandbox/approval политику и project rules.
- `scripts/`: выносите сюда повторяемые операции, которые должны работать стабильно и тестироваться.
- `templates/`: используйте как стартовую основу для brief/spec/handoff документов.
- `examples/`: показывайте на них новым участникам команды, как выглядит ожидаемый workflow.

## Быстрый старт

1. Клонируйте репозиторий и откройте `docs/getting-started.md`.
2. Проверьте trusted-mode для Codex, если хотите применять `.codex/config.toml`.
3. Посмотрите стартовое сообщение в `docs/start-prompts/initial-codex-message.md`.
4. Запустите локальные проверки:

```bash
ruff check .
pytest
python scripts/safe_publish_check.py .
```

5. Адаптируйте `AGENTS.md`, шаблоны и `docs/office/` под реальную терминологию и процессы.

## Как адаптировать под свой workflow

- Перепишите `templates/task-brief-template.md` под свои входы и критерии done.
- Обновите `docs/WORKFLOW-MAP.md` и `examples/workflows/` под свои реальные сценарии.
- Добавьте 1–2 deterministic script в `scripts/`, если у вас уже есть повторяемая рутина.
- Держите реальные секреты и production-ключи вне репозитория.
- Используйте `python scripts/update_project_indexes.py` и `python scripts/file_inventory.py --root . --output docs/REPO-INVENTORY.md --format md --max-depth 4` после структурных изменений.

## Что важно понимать заранее

- Это starter kit, а не готовая внутренняя платформа.
- Здесь нет реальных API-ключей, production-коннекторов и приватных данных.
- Некоторые документы в `docs/article/` написаны как сопроводительный материал к набору, а не как часть runtime.
- Репозиторий показывает организационный слой работы с Codex, а не заменяет инженерную дисциплину.
