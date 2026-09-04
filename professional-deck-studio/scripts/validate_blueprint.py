#!/usr/bin/env python3
"""Validate a completed Professional Deck Studio blueprint."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path


REQUIRED_HEADINGS = [
    "Document Control",
    "Deck Brief",
    "Evidence Foundation",
    "Archetype Decision Record",
    "Narrative Architecture",
    "Title-Only Ghost Deck",
    "Detailed Slide Contracts",
    "Visual Grammar Decision Record",
    "Batch Plan",
    "Change Control",
    "Blueprint QA",
    "Approval and Freeze",
]

GLOBAL_FIELDS = [
    "Blueprint version",
    "Blueprint status",
    "Blueprint owner",
    "Reviewers",
    "Approval date",
    "Batch size",
    "Evidence register",
    "Change log",
    "Data cut-off",
    "Working title",
    "Primary audience",
    "Audience starting point",
    "Governing management question",
    "Decision to drive",
    "Intended audience change",
    "Presentation context",
    "Duration",
    "Core slide scope",
    "Appendix scope",
    "Language",
    "Output formats",
    "Selected template",
    "Data time horizon",
    "Constraints",
    "Success criteria",
    "Primary archetype",
    "Governing proof sequence",
    "Governing thought",
    "Situation",
    "Complication",
    "Resolution",
    "Supporting pillars",
    "Executive-summary mapping",
    "Decision ask",
    "Appendix boundary",
    "Fixed template elements",
    "Canvas and safe area",
    "Editable-output constraints",
    "Semantic color roles",
    "Exhibit-variety plan",
    "Showcase slide 1",
    "Showcase slide 2",
    "Architecture approval",
    "Blueprint approval",
]

SLIDE_FIELDS = [
    "Slide ID",
    "Slide number",
    "Section",
    "Batch ID",
    "Classification",
    "Storyline role",
    "Management question",
    "Action title",
    "Message proved",
    "So what",
    "Audience outcome",
    "Content outline",
    "Key data",
    "Evidence IDs",
    "Caveats",
    "Principal exhibit",
    "Exhibit specification",
    "Design decision",
    "Proof test",
    "Exclusions",
    "Speaker opening",
    "Talking points",
    "Closing implication",
    "Transition in",
    "Transition out",
    "Approval status",
]

PLACEHOLDER_RE = re.compile(
    r"\{\{[^}\n]+\}\}|\b(?:TODO|TBD|TBC|PLACEHOLDER|LOREM)\b", re.IGNORECASE
)
SLIDE_HEADING_RE = re.compile(r"^### Slide (S\d{2,})\b.*$", re.MULTILINE)
FIELD_RE_TEMPLATE = r"^-\s*{field}:\s*(.+?)\s*$"
EVIDENCE_ID_RE = re.compile(r"\b[A-Z][A-Z0-9_]*-\d{2,}\b")


def value_for(text: str, field: str) -> str | None:
    match = re.search(
        FIELD_RE_TEMPLATE.format(field=re.escape(field)), text, re.MULTILINE
    )
    return match.group(1).strip() if match else None


def load_evidence_ids(path: Path) -> set[str]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or "evidence_id" not in reader.fieldnames:
            raise ValueError("evidence register is missing the evidence_id column")
        return {row["evidence_id"].strip() for row in reader if row.get("evidence_id")}


def split_slide_blocks(text: str) -> list[tuple[str, str]]:
    matches = list(SLIDE_HEADING_RE.finditer(text))
    blocks: list[tuple[str, str]] = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        blocks.append((match.group(1), text[match.start() : end]))
    return blocks


def validate(args: argparse.Namespace) -> tuple[list[str], list[str]]:
    path = Path(args.blueprint)
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []

    for heading in REQUIRED_HEADINGS:
        if not re.search(rf"^## {re.escape(heading)}\s*$", text, re.MULTILINE):
            errors.append(f"missing required section: {heading}")

    for field in GLOBAL_FIELDS:
        if value_for(text, field) is None:
            errors.append(f"missing required blueprint field: {field}")

    placeholders = sorted(set(PLACEHOLDER_RE.findall(text)))
    if placeholders:
        errors.append(f"unresolved placeholders found ({len(placeholders)})")

    status = value_for(text, "Blueprint status")
    if args.allow_provisional:
        if status not in {"APPROVED — FROZEN FOR DESIGN", "PROVISIONAL"}:
            errors.append("Blueprint status must be frozen or PROVISIONAL")
    elif status != "APPROVED — FROZEN FOR DESIGN":
        errors.append("Blueprint status must be APPROVED — FROZEN FOR DESIGN")

    batch_size_raw = value_for(text, "Batch size")
    try:
        batch_size = int(batch_size_raw or "")
        if batch_size < 1:
            raise ValueError
    except ValueError:
        batch_size = 0
        errors.append("Batch size must be a positive integer")

    evidence_ids: set[str] | None = None
    if args.evidence_register:
        try:
            evidence_ids = load_evidence_ids(Path(args.evidence_register))
        except (OSError, ValueError) as exc:
            errors.append(f"cannot read evidence register: {exc}")

    slides = split_slide_blocks(text)
    if not slides:
        errors.append("no Detailed Slide Contract blocks found")
        return errors, warnings

    seen_ids: list[str] = []
    batches: Counter[str] = Counter()
    approved = 0
    pre_contract_text = text.split("## Detailed Slide Contracts", 1)[0]

    for heading_id, block in slides:
        seen_ids.append(heading_id)
        missing = [field for field in SLIDE_FIELDS if value_for(block, field) is None]
        if missing:
            errors.append(f"{heading_id}: missing fields: {', '.join(missing)}")
            continue

        declared_id = value_for(block, "Slide ID")
        if declared_id != heading_id:
            errors.append(f"{heading_id}: declared Slide ID is {declared_id!r}")

        batch_id = value_for(block, "Batch ID") or ""
        if not re.fullmatch(r"B\d{2,}", batch_id):
            errors.append(f"{heading_id}: invalid Batch ID {batch_id!r}")
        else:
            batches[batch_id] += 1

        approval = value_for(block, "Approval status")
        if approval == "APPROVED":
            approved += 1
        elif status == "APPROVED — FROZEN FOR DESIGN":
            errors.append(f"{heading_id}: frozen blueprint requires APPROVED slide status")

        classification = value_for(block, "Classification") or ""
        if classification not in {"CORE", "SUPPORTING", "APPENDIX"}:
            errors.append(f"{heading_id}: invalid Classification {classification!r}")

        evidence_value = value_for(block, "Evidence IDs") or ""
        references = set(EVIDENCE_ID_RE.findall(evidence_value))
        explicit_non_evidence = evidence_value.upper().startswith(("N/A", "ASSUMPTION"))
        if not references and not explicit_non_evidence:
            errors.append(f"{heading_id}: Evidence IDs has no register ID or explicit assumption")
        if evidence_ids is not None:
            unresolved = sorted(references - evidence_ids)
            if unresolved:
                errors.append(f"{heading_id}: unresolved evidence IDs: {', '.join(unresolved)}")

        talking_points = value_for(block, "Talking points") or ""
        point_count = len([part for part in talking_points.split(";") if part.strip()])
        if point_count < 3 or point_count > 5:
            errors.append(
                f"{heading_id}: Talking points must contain 3–5 semicolon-separated points"
            )

        if heading_id not in pre_contract_text:
            warnings.append(f"{heading_id}: not found before Detailed Slide Contracts")

    duplicates = sorted(item for item, count in Counter(seen_ids).items() if count > 1)
    if duplicates:
        errors.append(f"duplicate slide IDs: {', '.join(duplicates)}")

    if batch_size:
        final_exception = (value_for(text, "Final batch exception") or "").upper()
        ordered_batches = sorted(batches)
        for batch_id in ordered_batches:
            count = batches[batch_id]
            is_last = batch_id == ordered_batches[-1]
            allowed_exception = is_last and final_exception.startswith("YES") and count < batch_size
            if count != batch_size and not allowed_exception:
                errors.append(
                    f"{batch_id}: contains {count} slides; expected exactly {batch_size}"
                )

    if approved != len(slides) and status == "APPROVED — FROZEN FOR DESIGN":
        errors.append(f"only {approved}/{len(slides)} slide contracts are APPROVED")

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("blueprint", help="completed deck blueprint Markdown file")
    parser.add_argument("--evidence-register", help="evidence register CSV path")
    parser.add_argument(
        "--allow-provisional",
        action="store_true",
        help="allow PROVISIONAL status for an explicitly requested rough prototype",
    )
    args = parser.parse_args()

    try:
        errors, warnings = validate(args)
    except OSError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2

    for warning in warnings:
        print(f"WARNING: {warning}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAIL: {len(errors)} error(s), {len(warnings)} warning(s)", file=sys.stderr)
        return 1

    print(f"PASS: blueprint is complete ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
