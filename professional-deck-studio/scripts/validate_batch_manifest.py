#!/usr/bin/env python3
"""Validate a Professional Deck Studio batch manifest."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_FIELDS = [
    "Batch ID",
    "Blueprint version",
    "Blueprint status",
    "Batch status",
    "Batch size",
    "Slides",
    "Narrative objective",
    "Question resolved",
    "Expected audience conclusion",
    "Evidence dependencies",
    "Bridge in",
    "Bridge out",
    "Exhibit plan",
    "Cross-slide consistency risks",
    "Content acceptance criteria",
    "Visual acceptance criteria",
    "Continuation rule",
    "Deviations from blueprint",
    "Change IDs",
]

PLACEHOLDER_RE = re.compile(
    r"\{\{[^}\n]+\}\}|\b(?:TODO|TBD|TBC|PLACEHOLDER|LOREM)\b", re.IGNORECASE
)


def value_for(text: str, field: str) -> str | None:
    match = re.search(rf"^-\s*{re.escape(field)}:\s*(.+?)\s*$", text, re.MULTILINE)
    return match.group(1).strip() if match else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", help="batch manifest Markdown file")
    parser.add_argument(
        "--allow-final-exception",
        action="store_true",
        help="allow a smaller final batch when documented in the manifest",
    )
    args = parser.parse_args()

    try:
        text = Path(args.manifest).read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2

    errors: list[str] = []
    if PLACEHOLDER_RE.search(text):
        errors.append("unresolved placeholder found")

    values: dict[str, str] = {}
    for field in REQUIRED_FIELDS:
        value = value_for(text, field)
        if value is None:
            errors.append(f"missing field: {field}")
        else:
            values[field] = value

    batch_id = values.get("Batch ID", "")
    if batch_id and not re.fullmatch(r"B\d{2,}", batch_id):
        errors.append(f"invalid Batch ID {batch_id!r}")

    try:
        batch_size = int(values.get("Batch size", ""))
        if batch_size < 1:
            raise ValueError
    except ValueError:
        batch_size = 0
        errors.append("Batch size must be a positive integer")

    slides = [part.strip() for part in values.get("Slides", "").split(";") if part.strip()]
    invalid_slides = [slide for slide in slides if not re.fullmatch(r"S\d{2,}", slide)]
    if invalid_slides:
        errors.append(f"invalid slide IDs: {', '.join(invalid_slides)}")
    if len(slides) != len(set(slides)):
        errors.append("duplicate slide IDs found")

    if batch_size and len(slides) != batch_size:
        exception_text = values.get("Deviations from blueprint", "").upper()
        valid_exception = args.allow_final_exception and "FINAL BATCH" in exception_text
        if not valid_exception:
            errors.append(
                f"manifest contains {len(slides)} slides; expected exactly {batch_size}"
            )

    blueprint_status = values.get("Blueprint status")
    if blueprint_status not in {"APPROVED — FROZEN FOR DESIGN", "PROVISIONAL"}:
        errors.append("Blueprint status must be frozen or PROVISIONAL")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAIL: {len(errors)} error(s)", file=sys.stderr)
        return 1

    print(f"PASS: {batch_id} contains {len(slides)} valid slide assignment(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
