---
name: publish-safe
description: Use before pushing, sharing, archiving, or exposing the project outside the local workspace so you can check for secrets, missing docs, and unsafe leftovers.
---

# Publish Safe

## Purpose

Prevent embarrassing or dangerous repository leaks.

## Workflow

1. Run:

```bash
python scripts/safe_publish_check.py .
python scripts/update_project_indexes.py
```

2. Confirm:
   - no secrets;
   - no accidental working dumps;
   - registries are up to date;
   - handoff is readable;
   - docs still match the actual project.
3. If issues are found, fix them or write a short explicit exception note before publish.

## Rule

Publishing is not a technical button.  
It is a business decision with technical hygiene attached.
