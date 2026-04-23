from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def test_update_project_indexes_cli(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parents[1]
    script = repo_root / "scripts" / "update_project_indexes.py"

    (tmp_path / ".agents" / "skills" / "demo").mkdir(parents=True)
    (tmp_path / ".agents" / "skills" / "demo" / "SKILL.md").write_text(
        "---\nname: demo\ndescription: demo skill\n---\n",
        encoding="utf-8",
    )
    (tmp_path / "scripts").mkdir(parents=True)
    (tmp_path / "scripts" / "demo.py").write_text(
        '\"\"\"Demo script.\"\"\"\n',
        encoding="utf-8",
    )
    (tmp_path / ".codex" / "agents").mkdir(parents=True)
    (tmp_path / ".codex" / "agents" / "demo.toml").write_text(
        'name = "demo_agent"\ndescription = "demo agent"\n',
        encoding="utf-8",
    )

    subprocess.run(
        [sys.executable, str(script), "--root", str(tmp_path)],
        check=True,
        cwd=tmp_path,
    )

    skill_registry = (tmp_path / "docs" / "SKILL-REGISTRY.md").read_text(encoding="utf-8")
    script_registry = (tmp_path / "docs" / "SCRIPT-REGISTRY.md").read_text(encoding="utf-8")
    agent_registry = (tmp_path / "docs" / "AGENT-REGISTRY.md").read_text(encoding="utf-8")

    assert "demo skill" in skill_registry
    assert "Demo script." in script_registry
    assert "demo_agent" in agent_registry
