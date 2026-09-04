# Deck Blueprint QA Rubric

Apply this rubric after deterministic validation and before setting the blueprint to `APPROVED — FROZEN FOR DESIGN`.

## Scoring

Score each dimension from 1 to 5:

- `1` — missing or materially unusable;
- `2` — present but ambiguous or weak;
- `3` — complete enough to execute with controlled judgment;
- `4` — clear, evidence-backed, and internally consistent;
- `5` — decision-ready, concise, and resilient to batch production.

Require every dimension to score at least 3. Require no critical failure.

## Dimensions

### 1. Brief clarity

Check whether audience, governing question, decision, context, scope, template, data cut-off, outputs, and success criteria are explicit.

Critical failure: no decision or intended audience response.

### 2. Archetype fit

Check whether one primary archetype governs the proof sequence and borrowed modules remain subordinate.

Critical failure: multiple equal archetypes or no link between archetype and management question.

### 3. Narrative coherence

Read only the governing thought, section conclusions, and action titles. Check whether the deck forms the shortest complete answer-led argument.

Critical failure: orphan section, repeated conclusion, slow reveal, or unresolved governing question.

### 4. Slide-contract completeness

Check whether every slide defines its claim, content, evidence, exhibit, design intent, speaker narrative, and transitions with enough specificity to prevent invention during design.

Critical failure: any core slide lacks a principal exhibit, evidence treatment, or explicit message.

### 5. Evidence integrity

Check source traceability, KPI definitions, units, periods, calculations, status separation, limitations, and reconciliation decisions.

Critical failure: unsupported headline claim, mixed evidence status, or unreconciled material number presented as final.

### 6. Vertical proof

Check whether each principal exhibit can actually prove its action title and whether annotations interpret rather than distract.

Critical failure: exhibit merely relates to the topic or requires unsupported inference.

### 7. Decision and implication clarity

Check whether every core slide answers “so what?” and whether the executive summary, recommendation, roadmap, risks, and decision ask align.

Critical failure: executive summary functions as an agenda or the deck ends without a required response.

### 8. Visual-intent readiness

Check template fidelity, semantic color roles, exhibit grammar, planned visual variety, showcase selection, editability constraints, and prohibited patterns.

Critical failure: design team must invent the primary exhibit or selected template cannot support the planned content.

### 9. Batch integrity

Check batch size, objectives, evidence dependencies, narrative bridges, and cross-batch continuity.

Critical failure: a batch can be implemented correctly in isolation but contradict or orphan another batch.

### 10. Change-control readiness

Check approval owners, version, freeze status, change-log path, and rules for reopening architecture or blueprint approval.

Critical failure: material content can change during production without traceability.

## Final approval checklist

Require:

- deterministic blueprint validation passes;
- evidence-register validation passes;
- all slide contracts are approved;
- no `TODO`, `TBD`, `TBC`, placeholder token, or unexplained `N/A` remains;
- title-only story passes;
- executive-summary assertions map to supporting slides;
- appendix does not contain evidence essential to the main decision;
- every batch has a valid manifest or complete plan;
- all ten rubric dimensions score at least 3; and
- the user explicitly approves the blueprint.

Record the scores and rationale in the blueprint. Do not freeze a blueprint by averaging away a failed dimension.
