---
name: automation-designer
description: Use when the user wants to turn repeatable office work into a workflow, script, or automation scenario and you need a proper spec before implementation.
---

# Automation Designer

## Purpose

Design automation before coding it.

## Use this skill when

- the user says "let's automate this";
- the task repeats and should become stable;
- multiple systems are involved;
- the workflow needs dry-run, rollback, logs, or ownership.

## Workflow

1. Read `templates/automation-spec-template.md`.
2. Define:
   - owner;
   - business goal;
   - trigger;
   - inputs and outputs;
   - validation;
   - error handling;
   - dry-run;
   - rollback / safe stop.
3. If the workflow deserves its own package, create a scaffold:

```bash
python scripts/new_automation_stub.py --slug <slug> --title "<human title>"
```

4. Save the design under `automations/<slug>/`.
5. Do not jump directly to real side effects until the spec exists.

## Design rule

Prefer the smallest automation that removes real repetitive load.  
Do not build a universal machine when a narrow, reliable utility is enough.
