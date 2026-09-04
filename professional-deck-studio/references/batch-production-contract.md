# Batch Production Contract

Use this contract when creating or materially improving a deck in two or more batches. Treat the frozen Deck Blueprint as the governing source of truth.

## Batch principle

Use batches to increase analytical and visual depth, not to partition the story into isolated mini-decks. Preserve full-deck horizontal logic while implementing a bounded group of slides.

Default to exactly three slides per batch unless the user approves and the blueprint records another size. Keep the final incomplete batch smaller only when the total slide count cannot be divided evenly and adding a slide would weaken the argument.

## Pre-batch gate

Before implementation:

1. Confirm `Blueprint status: APPROVED — FROZEN FOR DESIGN` or `PROVISIONAL` for an explicitly requested rough prototype.
2. Confirm that the batch manifest passes `scripts/validate_batch_manifest.py`.
3. Confirm that every assigned slide has a complete Detailed Slide Contract.
4. Confirm that required evidence IDs exist and their status has not changed.
5. Restate the batch objective, management question, bridge in, bridge out, and expected audience conclusion.
6. Identify any dependency on an unfinished prior or later slide.
7. Stop and raise a change request when the approved exhibit cannot prove the title with available evidence.

## Production sequence

For each slide:

1. Copy the final action title and content facts from the blueprint.
2. Implement the principal exhibit and approved reading order.
3. Preserve mandatory caveats and evidence-status labels.
4. Add only annotations that clarify the approved proof.
5. Preserve source traceability and speaker narrative.
6. Record the Hallmark pre-emit critique.
7. Render and inspect the slide with Huashu.

For the batch:

1. Read the three slides as one argument.
2. Confirm exhibit variety without forcing artificial variation.
3. Check terminology, units, status labels, colors, title grammar, and source treatment.
4. Check transition from the previous batch and setup for the next batch.
5. Run content, visual, HTML, and export QA as applicable.

## Permitted implementation adjustments

Allow these changes without reopening blueprint approval when meaning and proof remain unchanged:

- spacing and alignment;
- line breaks and typographic fit;
- column widths and chart-label placement;
- equivalent chart styling within the selected grammar;
- cropping and treatment of an approved image;
- minor annotation wording that does not add or alter a claim; and
- accessibility improvements such as contrast or font-size correction.

Record any material visual deviation in the batch manifest.

## Changes requiring approval

Open the change log before changing:

- action-title claim;
- slide order or section ownership;
- principal exhibit logic;
- key number, unit, period, or calculation;
- evidence status or caveat;
- recommendation, owner, timing, or decision ask;
- addition or removal of a core slide; or
- a transition that changes the governing proof sequence.

Reopen architecture approval for changes to the governing question, primary archetype, proof sequence, major section structure, recommendation, or decision ask. Reopen blueprint approval for the other content-level changes above.

## Batch QA checklist

Require all of the following:

- exact batch size or documented final-batch exception;
- all assigned slide contracts approved;
- title, message, data, evidence, caveat, and exhibit match the blueprint;
- every slide proves one message;
- no unsupported claim or invented metric;
- no unresolved placeholder;
- speaker notes and transitions remain aligned;
- full title chain remains coherent;
- no overflow, broken asset, unreadable text, or console error;
- Hallmark scores are at least 3/5 on all six dimensions; and
- every deviation is either implementation-only or recorded in the change log.

Mark the manifest `PASS` only after all checks pass. Continue automatically only when the user has authorized automatic continuation; otherwise present the batch for approval.
