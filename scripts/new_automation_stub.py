"""Create a minimal office automation package scaffold."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    if not value:
        raise ValueError("slug produced an empty value")
    return value


def write(path: Path, content: str, force: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not force:
        raise FileExistsError(f"refusing to overwrite existing file: {path}")
    path.write_text(content, encoding="utf-8")


def build_readme(slug: str, title: str, owner: str | None) -> str:
    owner_line = owner or "TODO"
    return f"""# {title}

## Slug
`{slug}`

## Owner
{owner_line}

## Goal
Опишите, какую повторяющуюся офисную нагрузку снимает эта automation.

## Contents
- `spec.md` — спецификация
- `runbook.md` — порядок запуска и проверки
- `inputs/` — ожидаемые входные материалы
- `outputs/` — ожидаемые результаты
"""


def build_spec(title: str, owner: str | None) -> str:
    owner_line = owner or "TODO"
    return f"""# Automation Spec: {title}

## Owner
{owner_line}

## Business goal

## Trigger

## Inputs

## Outputs

## Mapping

## Dry-run

## Error handling

## Rollback / safe stop

## Logging

## Success criteria
"""


def build_runbook(title: str) -> str:
    return f"""# Runbook: {title}

## Before first real run
- confirm spec is filled
- confirm dry-run exists
- confirm logs destination
- confirm fallback path

## After each meaningful change
- update spec if behavior changed
- update handoff if ownership changed
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a new automation scaffold")
    parser.add_argument("--slug", required=True, help="Automation slug")
    parser.add_argument("--title", required=True, help="Human title")
    parser.add_argument("--owner", required=False, help="Owner of the automation")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = parser.parse_args()

    slug = slugify(args.slug)
    root = Path("automations") / slug
    write(root / "README.md", build_readme(slug, args.title, args.owner), force=args.force)
    write(root / "spec.md", build_spec(args.title, args.owner), force=args.force)
    write(root / "runbook.md", build_runbook(args.title), force=args.force)
    write(root / "inputs" / ".gitkeep", "", force=args.force)
    write(root / "outputs" / ".gitkeep", "", force=args.force)
    print(f"Created automation scaffold at {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
