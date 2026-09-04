#!/usr/bin/env python3
"""Validate a Professional Deck Studio evidence register CSV."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path


REQUIRED_COLUMNS = [
    "evidence_id",
    "claim",
    "source",
    "source_date",
    "scope",
    "unit",
    "status",
    "calculation",
    "limitation",
    "slide_ids",
    "owner",
    "last_verified",
]

ALLOWED_STATUSES = {
    "OBSERVED",
    "CALCULATED",
    "PROVISIONAL",
    "SCENARIO",
    "ASSUMPTION",
    "CANDIDATE",
    "HOLD",
    "EFFECTIVE",
    "CONTEXTUAL",
}

PLACEHOLDER_RE = re.compile(
    r"\{\{[^}\n]+\}\}|\b(?:TODO|TBD|TBC|PLACEHOLDER|LOREM)\b", re.IGNORECASE
)


def valid_date(value: str) -> bool:
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("register", help="evidence register CSV path")
    args = parser.parse_args()

    path = Path(args.register)
    errors: list[str] = []
    try:
        with path.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            fieldnames = reader.fieldnames or []
            missing_columns = [col for col in REQUIRED_COLUMNS if col not in fieldnames]
            if missing_columns:
                errors.append(f"missing columns: {', '.join(missing_columns)}")
            rows = list(reader)
    except OSError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2

    if not rows:
        errors.append("register contains no evidence rows")

    ids: list[str] = []
    for index, row in enumerate(rows, start=2):
        evidence_id = (row.get("evidence_id") or "").strip()
        ids.append(evidence_id)
        if not re.fullmatch(r"[A-Z][A-Z0-9_]*-\d{2,}", evidence_id):
            errors.append(f"row {index}: invalid evidence_id {evidence_id!r}")

        for column in REQUIRED_COLUMNS:
            value = (row.get(column) or "").strip()
            if not value:
                errors.append(f"row {index}: empty {column}")
            elif PLACEHOLDER_RE.search(value):
                errors.append(f"row {index}: unresolved placeholder in {column}")

        status = (row.get("status") or "").strip().upper()
        if status not in ALLOWED_STATUSES:
            errors.append(f"row {index}: unsupported status {status!r}")

        for column in ("source_date", "last_verified"):
            value = (row.get(column) or "").strip()
            if value and not valid_date(value):
                errors.append(f"row {index}: {column} must use YYYY-MM-DD")

        slide_ids = (row.get("slide_ids") or "").strip()
        if slide_ids and not slide_ids.upper().startswith("N/A"):
            for slide_id in [part.strip() for part in slide_ids.split(";")]:
                if not re.fullmatch(r"S\d{2,}", slide_id):
                    errors.append(f"row {index}: invalid slide ID {slide_id!r}")

    duplicates = sorted(item for item, count in Counter(ids).items() if item and count > 1)
    if duplicates:
        errors.append(f"duplicate evidence IDs: {', '.join(duplicates)}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAIL: {len(errors)} error(s)", file=sys.stderr)
        return 1

    print(f"PASS: {len(rows)} evidence row(s) validated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
