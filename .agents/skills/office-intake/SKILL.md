---
name: office-intake
description: Use when the user brings a raw office request, fuzzy brief, or half-formed business idea that must be turned into a structured task before implementation starts.
---

# Office Intake

## Purpose

Convert raw office work into a task that is clear, limited, and transferable.

## Use this skill when

- the request is still vague;
- the user mixes goal, ideas, and implementation in one message;
- there is no clear deliverable yet;
- you need to decide whether the task belongs to document work, automation design, transcript processing, integration planning, or review.

## Do not use this skill when

- the task is already fully specified;
- the user explicitly asks to modify one known file in one known way;
- the work is already in execution and only needs a small targeted change.

## Workflow

1. Read `AGENTS.md`, `docs/WORKFLOW-MAP.md`, and `templates/task-brief-template.md`.
2. Infer the business objective from the request.
3. Separate:
   - goal;
   - inputs;
   - constraints;
   - desired output;
   - unknowns;
   - next step.
4. Create or update `docs/tasks/<slug>.md`.
5. If the request looks repeatable, explicitly note whether it should become:
   - a skill;
   - a script;
   - an automation package;
   - a pure document workflow.

## Output standard

A good result of this skill is a brief that another agent can execute without rereading the original long conversation.

## Helpful commands

You may use:
- `python scripts/file_inventory.py --root . --output docs/REPO-INVENTORY.md --format md --max-depth 4`
- `python scripts/update_project_indexes.py`
