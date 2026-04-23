from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def seed_required_files(tmp_path: Path) -> None:
    required_files = [
        "README.md",
        "AGENTS.md",
        "LICENSE",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "SECURITY.md",
        "docs/HANDOFF.md",
        "docs/getting-started.md",
        "docs/archive-manifest.md",
        "docs/public-release-notes.md",
        "docs/start-prompts/initial-codex-message.md",
        "docs/article/codex-office-article.md",
        "docs/article/codex-office-article.docx",
        "docs/SCRIPT-REGISTRY.md",
        "docs/SKILL-REGISTRY.md",
        "docs/AGENT-REGISTRY.md",
    ]
    for relative in required_files:
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("ok", encoding="utf-8")


def test_safe_publish_check_finds_secret(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parents[1]
    script = repo_root / "scripts" / "safe_publish_check.py"

    seed_required_files(tmp_path)

    secret_file = tmp_path / "notes.txt"
    secret_text = "OPENAI" + "_API_KEY=secret"
    secret_file.write_text(secret_text, encoding="utf-8")

    result = subprocess.run(
        [sys.executable, str(script), str(tmp_path)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 1
    assert "secret_like_pattern" in result.stdout


def test_safe_publish_check_finds_local_reference(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parents[1]
    script = repo_root / "scripts" / "safe_publish_check.py"

    seed_required_files(tmp_path)

    leaked_path = tmp_path / "docs" / "note.md"
    leaked_path.write_text(
        "Source draft copied from " + "/" + "Users/demo/private/project/notes.md",
        encoding="utf-8",
    )

    result = subprocess.run(
        [sys.executable, str(script), str(tmp_path)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )

    assert result.returncode == 1
    assert "local_reference" in result.stdout
