"""Generate a simple repository inventory in Markdown or JSON."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

EXCLUDE_DIRS = {
    ".git",
    ".hg",
    ".svn",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".venv",
    "venv",
    "node_modules",
    ".next",
    "dist",
    "build",
}


def walk(root: Path, max_depth: int) -> list[dict[str, str | int]]:
    items: list[dict[str, str | int]] = []
    root = root.resolve()

    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if any(part in EXCLUDE_DIRS for part in relative.parts):
            continue
        depth = len(relative.parts)
        if depth > max_depth:
            continue
        item_type = "dir" if path.is_dir() else "file"
        size = 0 if path.is_dir() else path.stat().st_size
        items.append({"path": str(relative), "type": item_type, "depth": depth, "size": size})
    return items


def render_markdown(items: list[dict[str, str | int]], root_name: str) -> str:
    lines = [f"# Inventory for `{root_name}`", "", "| Path | Type | Depth | Size |", "|---|---:|---:|---:|"]
    for item in items:
        lines.append(
            f"| `{item['path']}` | {item['type']} | {item['depth']} | {item['size']} |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a repository inventory")
    parser.add_argument("--root", type=Path, default=Path("."), help="Repository root")
    parser.add_argument("--output", type=Path, required=True, help="Output file")
    parser.add_argument(
        "--format",
        choices=("md", "json"),
        default="md",
        help="Output format",
    )
    parser.add_argument("--max-depth", type=int, default=4, help="Maximum depth to include")
    args = parser.parse_args()

    items = walk(args.root, max_depth=args.max_depth)
    args.output.parent.mkdir(parents=True, exist_ok=True)

    if args.format == "json":
        args.output.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        args.output.write_text(
            render_markdown(items, root_name=args.root.resolve().name),
            encoding="utf-8",
        )

    print(f"Wrote inventory to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
