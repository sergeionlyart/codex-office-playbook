"""Scan skills, scripts, and agents and regenerate project registries."""

from __future__ import annotations

import ast
import argparse
import tomllib
from pathlib import Path


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---"):
        return {}
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}
    frontmatter = {}
    for raw_line in parts[1].splitlines():
        line = raw_line.strip()
        if not line or ":" not in line:
            continue
        key, value = line.split(":", 1)
        frontmatter[key.strip()] = value.strip()
    return frontmatter


def parse_skill(skill_md: Path, root: Path) -> dict[str, str]:
    content = skill_md.read_text(encoding="utf-8")
    data = parse_frontmatter(content)
    return {
        "name": data.get("name", skill_md.parent.name),
        "description": data.get("description", "").strip(),
        "path": str(skill_md.relative_to(root)),
    }


def parse_script(script_path: Path, root: Path) -> dict[str, str]:
    module = ast.parse(script_path.read_text(encoding="utf-8"))
    docstring = ast.get_docstring(module) or ""
    summary = docstring.splitlines()[0].strip() if docstring else ""
    return {"name": script_path.stem, "description": summary, "path": str(script_path.relative_to(root))}


def parse_agent(agent_path: Path, root: Path) -> dict[str, str]:
    data = tomllib.loads(agent_path.read_text(encoding="utf-8"))
    return {
        "name": str(data.get("name", agent_path.stem)),
        "description": str(data.get("description", "")).strip(),
        "path": str(agent_path.relative_to(root)),
    }


def render_registry(title: str, items: list[dict[str, str]]) -> str:
    lines = [f"# {title}", "", "| Name | Description | Path |", "|---|---|---|"]
    for item in items:
        description = item["description"].replace("|", "\\|")
        lines.append(f"| `{item['name']}` | {description} | `{item['path']}` |")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Regenerate skills/scripts/agents registries")
    parser.add_argument("--root", type=Path, default=Path("."), help="Project root")
    args = parser.parse_args()

    root = args.root.resolve()
    skills = sorted((root / ".agents" / "skills").glob("*/SKILL.md"))
    scripts = sorted(
        path for path in (root / "scripts").glob("*.py") if path.name != "__init__.py"
    )
    agents = sorted((root / ".codex" / "agents").glob("*.toml"))

    skill_items = [parse_skill(path, root=root) for path in skills]
    script_items = [parse_script(path, root=root) for path in scripts]
    agent_items = [parse_agent(path, root=root) for path in agents]

    docs = root / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    (docs / "SKILL-REGISTRY.md").write_text(
        render_registry("SKILL-REGISTRY", skill_items),
        encoding="utf-8",
    )
    (docs / "SCRIPT-REGISTRY.md").write_text(
        render_registry("SCRIPT-REGISTRY", script_items),
        encoding="utf-8",
    )
    (docs / "AGENT-REGISTRY.md").write_text(
        render_registry("AGENT-REGISTRY", agent_items),
        encoding="utf-8",
    )

    print("Updated docs/SKILL-REGISTRY.md")
    print("Updated docs/SCRIPT-REGISTRY.md")
    print("Updated docs/AGENT-REGISTRY.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
