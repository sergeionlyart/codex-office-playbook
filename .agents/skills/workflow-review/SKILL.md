---
name: workflow-review
description: Use when the project has grown messy and you need to review skills, scripts, roles, registries, and process design to simplify the office operating contour.
---

# Workflow Review

## Purpose

Refactor the office operating system itself.

## Workflow

1. Inventory the project:

```bash
python scripts/file_inventory.py --root . --output docs/REPO-INVENTORY.md --format md --max-depth 4
python scripts/update_project_indexes.py
```

2. Review:
   - duplicated skills;
   - overgrown scripts;
   - undocumented workflows;
   - missing handoff notes;
   - missing ownership;
   - areas where probabilistic work should become deterministic.
3. Produce a compact review note with:
   - what to merge;
   - what to split;
   - what to archive;
   - what to harden.

## Good result

A smaller, sharper, more teachable project.
