---
name: office-script-scaffold
description: Use when a repeated office action should become a deterministic script with a stable CLI, a test stub, and a short documentation note.
---

# Office Script Scaffold

## Purpose

Convert repeatable office work into a maintainable script.

## Workflow

1. Confirm the task is narrow enough to be deterministic.
2. Create a scaffold:

```bash
python scripts/new_script_scaffold.py --name <script-name> --description "<what the script does>"
```

3. Inspect the generated:
   - `scripts/<name>.py`
   - `tests/test_<name>.py`
   - `docs/script-notes/<name>.md`

4. Implement only one responsibility per script.
5. Add or refine examples in the script note.
6. Update indexes with:

```bash
python scripts/update_project_indexes.py
```

## Design rules

- CLI first.
- Explicit inputs and outputs.
- No hidden side effects.
- Keep the script small enough that a future teammate can rewrite it in one sitting.
