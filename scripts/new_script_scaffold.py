"""Scaffold a new deterministic office script, its test stub, and a note."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "_", value)
    value = re.sub(r"_+", "_", value).strip("_")
    if not value:
        raise ValueError("name produced an empty slug")
    if value[0].isdigit():
        value = f"script_{value}"
    return value


def render_script(description: str) -> str:
    template = """\
\"\"\"__DESCRIPTION__\"\"\"

from __future__ import annotations

import argparse
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__DESCRIPTION_REPR__)
    parser.add_argument("--input", type=Path, help="Input path", required=False)
    parser.add_argument("--output", type=Path, help="Output path", required=False)
    return parser


def run(input_path: Path | None, output_path: Path | None) -> int:
    \"\"\"Implement the business logic here.\"\"\"
    if input_path:
        print(f"Input: {input_path}")
    if output_path:
        print(f"Output: {output_path}")
    return 0


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return run(args.input, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
"""
    return (
        template
        .replace("__DESCRIPTION__", description)
        .replace("__DESCRIPTION_REPR__", repr(description))
    )


def render_test(name: str) -> str:
    return f"""from pathlib import Path

from scripts.{name} import build_parser, run


def test_build_parser_smoke() -> None:
    parser = build_parser()
    args = parser.parse_args([])
    assert args.input is None
    assert args.output is None


def test_run_smoke(tmp_path: Path) -> None:
    result = run(tmp_path / "in.txt", tmp_path / "out.txt")
    assert result == 0
"""


def render_note(name: str, description: str) -> str:
    return f"""# Script Note: `{name}`

## Purpose
{description}

## Suggested usage
```bash
python scripts/{name}.py --input path/to/input --output path/to/output
```

## What to refine next
- tighten arguments
- add real validation
- expand tests
"""


def create_file(path: Path, content: str, force: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not force:
        raise FileExistsError(f"refusing to overwrite existing file: {path}")
    path.write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a new script file, test stub, and documentation note."
    )
    parser.add_argument("--name", required=True, help="Human or machine name of the script")
    parser.add_argument("--description", required=True, help="Short description of the script")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = parser.parse_args()

    script_name = slugify(args.name)
    script_path = Path("scripts") / f"{script_name}.py"
    test_path = Path("tests") / f"test_{script_name}.py"
    note_path = Path("docs") / "script-notes" / f"{script_name}.md"

    create_file(script_path, render_script(args.description), force=args.force)
    create_file(test_path, render_test(script_name), force=args.force)
    create_file(note_path, render_note(script_name, args.description), force=args.force)

    print(f"Created {script_path}")
    print(f"Created {test_path}")
    print(f"Created {note_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
