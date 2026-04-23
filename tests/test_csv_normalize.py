from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path


def test_csv_normalize_cli(tmp_path: Path) -> None:
    source = tmp_path / "input.csv"
    target = tmp_path / "output.csv"
    source.write_text(
        "Name , Phone Number\n Alice , 123 \n Alice , 123 \n Bob , 456 \n",
        encoding="utf-8",
    )

    repo_root = Path(__file__).resolve().parents[1]
    script = repo_root / "scripts" / "csv_normalize.py"
    subprocess.run(
        [
            sys.executable,
            str(script),
            "--input",
            str(source),
            "--output",
            str(target),
            "--dedupe-by",
            "name,phone_number",
        ],
        check=True,
        cwd=tmp_path,
    )

    with target.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))

    assert rows == [
        {"name": "Alice", "phone_number": "123"},
        {"name": "Bob", "phone_number": "456"},
    ]
