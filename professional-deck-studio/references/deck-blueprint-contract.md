# Deck Blueprint Contract

Use the Deck Blueprint as the final content and design-intent source of truth for any full-deck, material restructure, or multi-batch production. Complete and approve it before creating showcase slides or visual files.

## Purpose

Prevent local slide decisions from weakening the full-deck argument. Lock what each slide must prove, which evidence supports it, how the audience should interpret it, and what visual form should carry the proof.

The blueprint is not a title list and not a design mock-up. It is the contract between analysis, narrative, evidence, presentation, and visual implementation.

## Required document structure

Use `assets/deck-blueprint-template.md`. Keep all required sections even when a field is not applicable; write `N/A — <reason>` instead of leaving it blank.

### 1. Document control

Record:

- blueprint version;
- blueprint status;
- owner;
- reviewers;
- approval date;
- selected batch size;
- evidence-register path;
- change-log path; and
- last data cut-off.

Use one of these statuses:

`DRAFT`, `EVIDENCE CHECKED`, `ARCHITECTURE APPROVED`, `CONTENT COMPLETE`, `APPROVED — FROZEN FOR DESIGN`, `IN PRODUCTION`, `CHANGE REQUESTED`, or `FINAL`.

### 2. Deck brief

Record:

- working title;
- audience and their existing knowledge;
- governing management question;
- decision the deck must drive;
- intended change in understanding, belief, or action;
- presentation context and duration;
- core-slide and appendix scope;
- language and output formats;
- selected template and asset location;
- data cut-off and time horizon;
- material constraints; and
- measurable success criteria.

Reject a brief that says the deck is merely informational. Restate the intended management response, even when the response is monitoring, escalation, alignment, or preparation.

### 3. Evidence foundation

Summarize the evidence inventory and link the evidence register. Record:

- source families and owners;
- KPI definitions, periods, units, and calculation rules;
- reconciliation issues and chosen treatment;
- missing data and consequences;
- claim permissions and prohibited interpretations;
- status taxonomy used in the deck; and
- material evidence dependencies that can block a slide.

Keep statuses distinct. Use explicit labels such as `OBSERVED`, `CALCULATED`, `PROVISIONAL`, `SCENARIO`, `ASSUMPTION`, `CANDIDATE`, `HOLD`, `EFFECTIVE`, or `CONTEXTUAL`.

### 4. Archetype decision record

Record:

- primary archetype;
- governing question or decision;
- reason for fit;
- governing proof sequence;
- borrowed modules and why each is necessary;
- closest rejected alternative and reason;
- risk of becoming a frankendeck; and
- rule that keeps the borrowed module subordinate to the backbone.

Select one primary archetype. Do not use a list of equally weighted archetypes.

### 5. Narrative architecture

Record:

- governing thought in one answer-led sentence;
- Situation, Complication, and Resolution or an equivalent answer-led arc;
- three to five supporting pillars;
- management question and conclusion for every section;
- executive-summary mapping to the supporting sections;
- decision ask and its supporting proof;
- material risks and implementation logic; and
- appendix boundary.

Make every section create the need for the next section. Remove orphan sections and repeated conclusions.

### 6. Title-only ghost deck

For every slide, record:

- slide ID and number;
- section;
- action title;
- storyline role;
- management question answered;
- bridge from the prior slide;
- bridge to the next slide; and
- classification as `CORE`, `SUPPORTING`, or `APPENDIX`.

Read the titles without slide bodies. Require coherent horizontal logic and a complete answer to the governing question.

### 7. Detailed Slide Contracts

Create one contract per slide. Use these fields exactly so the validator can check completeness.

| Field | Requirement |
| --- | --- |
| Slide ID | Unique identifier such as `S01` |
| Slide number | Final planned sequence number |
| Section | Section name |
| Batch ID | Batch assignment such as `B01` |
| Classification | `CORE`, `SUPPORTING`, or `APPENDIX` |
| Storyline role | Situation, complication, resolution, implementation, decision, or explicit section question |
| Management question | Question the slide resolves |
| Action title | Final answer-led title; allow a topic title only for cover, divider, or reference-only appendix |
| Message proved | One proposition the audience should accept |
| So what | Explicit implication for the audience |
| Audience outcome | What the audience should understand, believe, decide, or do |
| Content outline | Ordered content blocks; specific enough that implementation does not invent material |
| Key data | Exact values, periods, units, calculations, or `N/A — <reason>` |
| Evidence IDs | Register IDs or an explicit assumption reference |
| Caveats | Material limitations and mandatory labels |
| Principal exhibit | Single dominant proof form |
| Exhibit specification | Categories, axes, series, comparison, benchmark, flow, labels, annotation, or decision logic |
| Design decision | Composition, hierarchy, focal point, visual emphasis, color meaning, and reading order |
| Proof test | Explanation of how the exhibit proves the action title |
| Exclusions | Material deliberately omitted or moved to appendix |
| Speaker opening | First spoken line or framing |
| Talking points | Three to five semicolon-separated points |
| Closing implication | Final spoken implication |
| Transition in | Link from the prior slide |
| Transition out | Reason the next slide follows |
| Approval status | `DRAFT`, `REVIEWED`, `APPROVED`, or `CHANGE REQUESTED` |

Avoid vague values such as `add chart`, `use available data`, `make visual`, or `explain issue`. Name the analytical comparison, fields, evidence, and emphasis.

### 8. Visual grammar decision record

Record intent before implementation:

- selected template and fixed elements;
- canvas, grid, safe area, and editable-output constraints;
- title, subtitle, masthead, footer, and source treatment;
- typography hierarchy and minimum readable sizes;
- semantic color roles;
- chart, table, process, roadmap, risk, and technical-evidence grammar;
- annotation and evidence-status treatment;
- image-use rules;
- prohibited patterns;
- planned exhibit variety across the deck; and
- two showcase slides and why they test the grammar.

Define design intent without prematurely specifying every pixel. Leave implementation craft to Hallmark and Huashu within the approved bounds.

### 9. Batch plan

Record:

- batch size;
- slides in every batch;
- narrative objective and question resolved by every batch;
- evidence dependencies;
- bridge in and bridge out;
- planned exhibit mix;
- cross-slide consistency risks; and
- approval or automatic-continuation rule.

Use `assets/batch-manifest-template.md` for execution manifests.

### 10. Change control

Define which changes reopen architecture approval, which reopen blueprint approval, and which are implementation-only adjustments. Link the change log.

### 11. Approval and freeze

Freeze only when:

- all required sections are complete;
- every slide contract is `APPROVED`;
- all evidence IDs resolve or are explicitly identified as assumptions;
- no unresolved placeholder remains;
- the action-title chain passes;
- the executive summary maps to the core proof;
- batch assignments are complete; and
- the user explicitly approves the blueprint.

Record exactly:

`Blueprint status: APPROVED — FROZEN FOR DESIGN`

## Relationship to visual production

Use the blueprint to constrain content and intent, not to eliminate design judgment. Allow Hallmark to refine composition and Huashu to solve HTML/PPTX implementation details, but prohibit either stage from changing the governing claim, evidence meaning, caveat, or proof logic without a logged change request.
