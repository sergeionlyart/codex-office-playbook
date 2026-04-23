from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def test_new_script_scaffold_cli(tmp_path: Path) -> None:
    repo_root = Path(__file__).resolve().parents[1]
    script = repo_root / "scripts" / "new_script_scaffold.py"

    subprocess.run(
        [
            sys.executable,
            str(script),
            "--name",
            "CRM Export Cleaner",
            "--description",
            "Clean a CRM export.",
        ],
        check=True,
        cwd=tmp_path,
    )

    assert (tmp_path / "scripts" / "crm_export_cleaner.py").exists()
    assert (tmp_path / "tests" / "test_crm_export_cleaner.py").exists()
    assert (tmp_path / "docs" / "script-notes" / "crm_export_cleaner.md").exists()
