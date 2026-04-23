---
name: crm-integration-planner
description: Use when the task involves website, CRM, Notion, email, calendar, spreadsheets, or other business systems and you must plan the integration before writing it.
---

# CRM Integration Planner

## Purpose

Design the bridge before building the bridge.

## Workflow

1. Identify all source and target systems.
2. Decide which system is the source of truth.
3. Use `templates/crm-mapping-template.csv` as the first mapping draft.
4. Describe:
   - auth boundary;
   - field mapping;
   - duplicate prevention;
   - dry-run mode;
   - logging;
   - manual fallback.
5. Save the plan under `integrations/<slug>/README.md`.

## Rule

No secrets in the repo.  
No real production write operations before mapping and dry-run are documented.
