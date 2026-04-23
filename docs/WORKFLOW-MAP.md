# WORKFLOW-MAP

Ниже — базовая карта того, как этот комплект мыслит офисную работу.

## 1. Intake → Brief

Когда пользователь приносит сырую задачу:
- включай skill `office-intake`;
- создавай `docs/tasks/<slug>.md`;
- фиксируй цель, входы, ограничения, выходы, риски и done criteria.

## 2. Brief → Document

Если нужен документ:
- используй skill `document-packet`;
- опирайся на шаблоны в `templates/`;
- сохраняй материалы в `deliverables/<slug>/`.

## 3. Brief → Automation Design

Если запрос повторяемый:
- используй skill `automation-designer`;
- создавай `automations/<slug>/spec.md`;
- при необходимости scaffold'и структуру через `python scripts/new_automation_stub.py`.

## 4. Transcript / Meeting → Actions

Если входом является звонок, видео, YouTube-ролик или стенограмма:
- используй skill `transcript-brief`;
- выводи summary, action items, follow-up и список недостающих фактов.

## 5. External Systems → Integration Plan

Если задача касается сайта, CRM, Notion, email, календаря:
- используй skill `crm-integration-planner`;
- сначала проектируй маппинг и dry-run;
- только затем переходи к кодированию.

## 6. New Repetition → Script

Если действие повторяется и должно быть стабильным:
- используй skill `office-script-scaffold`;
- выноси процедуру в `scripts/`;
- добавляй тестовый каркас и заметку в `docs/script-notes/`.

## 7. Before Share / Push → Publish Safe

Перед публикацией наружу:
- используй skill `publish-safe`;
- запускай `python scripts/safe_publish_check.py .`;
- обновляй реестры;
- проверяй, что в проекте нет секретов, абсолютных локальных путей и случайных рабочих данных.
