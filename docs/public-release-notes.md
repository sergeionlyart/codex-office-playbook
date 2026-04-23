# Public Release Notes

## 2026-04-23

Первая публичная сборка `codex-office-playbook`.

### Что вошло

- публичный starter kit с `AGENTS.md`, `.agents/`, `.codex/`, `scripts/`, `tests/`, `templates/` и `examples/`;
- адаптированный README для внешней аудитории;
- public docs для onboarding, manifest, release notes и start prompt;
- сопроводительная статья в Markdown и DOCX;
- repository hygiene files: `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `.gitignore`.

### Что было нормализовано

- исходный предметный слой разложен на `templates/`, `examples/` и `docs/office/`;
- проверка публикации усилена поиском абсолютных локальных путей и локальных service URL;
- в `.codex` убраны локальные placeholder references, которые могли выглядеть как внутренняя среда.

### Что намеренно не публикуется

- remote и история текущего внутреннего рабочего репозитория;
- secrets, keys, персональные данные и рабочие выгрузки;
- привязка публичного репозитория к текущему локальному Git-контексту.
