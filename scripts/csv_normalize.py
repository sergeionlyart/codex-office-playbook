"""Normalize CSV headers and optionally deduplicate rows."""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


def normalize_header(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "_", value)
    value = re.sub(r"_+", "_", value).strip("_")
    return value


def normalize_cell(value: str | None) -> str:
    return (value or "").strip()


def dedupe_key(row: dict[str, str], key_fields: list[str]) -> tuple[str, ...]:
    return tuple(row.get(field, "") for field in key_fields)


def main() -> int:
    parser = argparse.ArgumentParser(description="Normalize CSV headers and rows")
    parser.add_argument("--input", type=Path, required=True, help="Source CSV")
    parser.add_argument("--output", type=Path, required=True, help="Target CSV")
    parser.add_argument(
        "--dedupe-by",
        default="",
        help="Comma-separated list of normalized columns to deduplicate by",
    )
    parser.add_argument(
        "--drop-empty-rows",
        action="store_true",
        help="Drop rows where every value becomes empty after normalization",
    )
    args = parser.parse_args()

    with args.input.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if reader.fieldnames is None:
            raise ValueError("CSV has no header")
        normalized_headers = [normalize_header(name) for name in reader.fieldnames]

        rows: list[dict[str, str]] = []
        for raw_row in reader:
            row = {
                normalized_headers[index]: normalize_cell(raw_row.get(field_name))
                for index, field_name in enumerate(reader.fieldnames)
            }
            if args.drop_empty_rows and not any(row.values()):
                continue
            rows.append(row)

    dedupe_fields = [normalize_header(item) for item in args.dedupe_by.split(",") if item.strip()]
    if dedupe_fields:
        seen: set[tuple[str, ...]] = set()
        deduped_rows: list[dict[str, str]] = []
        for row in rows:
            key = dedupe_key(row, dedupe_fields)
            if key in seen:
                continue
            seen.add(key)
            deduped_rows.append(row)
        rows = deduped_rows

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=normalized_headers)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote normalized CSV to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
