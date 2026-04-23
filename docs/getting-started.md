# Getting Started

## 1. Когда этот starter kit уместен

Комплект лучше всего подходит, если у вас уже есть повторяющаяся office-нагрузка:
- документы и follow-up;
- разбор встреч и стенограмм;
- ручные CRM-операции;
- подготовка integration plan;
- повторяемые интеллектуальные задачи, которые хочется сделать переносимыми.

## 2. Базовый порядок запуска

1. Клонируйте репозиторий в отдельную рабочую директорию.
2. Прочитайте `README.md`, `AGENTS.md`, `docs/START-HERE.md` и `.codex/README.md`.
3. Проверьте, что проект trusted для Codex, если хотите использовать `.codex/config.toml`.
4. Откройте `docs/start-prompts/initial-codex-message.md` и адаптируйте стартовый prompt под свой проект.
5. Посмотрите `templates/` и `examples/workflows/`, затем перепишите их под свои реальные процессы.

## 3. Локальная проверка

```bash
ruff check .
pytest
python scripts/safe_publish_check.py .
```

Если вы меняли структуру или registries, дополнительно запустите:

```bash
python scripts/update_project_indexes.py
python scripts/file_inventory.py --root . --output docs/REPO-INVENTORY.md --format md --max-depth 4
```

## 4. Как расти дальше

Сначала:
- brief;
- templates;
- workflow examples;
- handoff;
- 1–2 deterministic scripts.

Потом:
- skills под повторяющиеся интеллектуальные процедуры;
- кастомные agent roles;
- integration planning;
- dry-run automation.

Затем:
- безопасные внешние интеграции;
- отдельные automation packages;
- более строгая publish policy под вашу среду.

## 5. Чего здесь специально нет

- production-ключей;
- реальных внешних коннекторов;
- секретных URL;
- внутренних рабочих выгрузок;
- отраслевой настройки под один конкретный бизнес.
