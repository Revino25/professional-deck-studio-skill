---
name: professional-deck-studio
description: This skill should be used when creating, reviewing, or improving professional deck content, slides, investor and fundraising pitch decks, investment cases, reports, memos, one-pagers, proposals, or consulting-style executive documents, including storyline, Hallmark-led design review, and Huashu-led slide production.
---

# Professional Deck Studio

Comprehensive workflow for professional decks. This skill contains the full McKinsey-style content methodology as a bundled reference and bootstraps visual/image dependencies when they are missing.

## Bundled Content Method

For content work, read `references/mckinsey-slide-craft-full.md`. It is the full integrated McKinsey Slide Craft method and is the source of truth for deck content, storyline, SCR, Pyramid Principle, action titles, evidence framing, and content QA.

For deck architecture work, also read `references/mckinsey-deck-structure-patterns.md` when creating or restructuring a ghost deck, comparing a deck with consulting examples, or selecting an evidence-backed storyline archetype. Treat the archetypes as adaptive patterns under the bundled content method, never as fixed page templates.

For full-deck creation, material restructuring, or production in multiple batches, also read:

- `references/deck-blueprint-contract.md` for the mandatory pre-design source of truth;
- `references/batch-production-contract.md` for batch boundaries, narrative continuity, and change control; and
- `references/blueprint-qa-rubric.md` for architecture, slide-contract, evidence, and freeze checks.

Start from `assets/deck-blueprint-template.md`, `assets/evidence-register-template.csv`, `assets/batch-manifest-template.md`, and `assets/change-log-template.md` rather than recreating these structures.

## Dependency Bootstrap

`huashu-design`, `hallmark`, and `generate-image` are runtime dependencies for their corresponding work. Before using a required dependency, check whether it is available in the current skill list or on disk. If a required dependency is missing, attempt this bootstrap first; continue with a reduced fallback only if install is impossible or the user declines approval.

### huashu-design

Use for slide visuals, HTML-first deck production, aesthetic QA, export guidance, and render verification.

1. If `huashu-design` is available as a skill, use it normally.
2. If it is not available, check common local sources:
   - `~/.agents/skills/huashu-design`
   - `~/.codex/skills/huashu-design`
   - any user-provided local `huashu-design` skill folder
3. If a local source exists, ask for approval to install or symlink it into `~/.codex/skills/huashu-design` before creating or reviewing visual slides.
4. If no local source exists, ask the user to provide a local path or install source. Do not invent a remote source.

### hallmark

Use alongside `huashu-design` for visual direction and anti-AI-slop discipline in visual deck work. Do not use it as a replacement for `huashu-design`.

1. If `hallmark` is available as a skill, use it for visual grammar, structural variety, pre-emit critique, and anti-pattern review.
2. If it is not available, check common local sources:
   - `~/.codex/skills/hallmark`
   - `~/.agents/skills/hallmark`
   - any user-provided local `hallmark` skill folder
3. If a local source exists, ask for approval to install or symlink it into `~/.codex/skills/hallmark` before a visual-deck task.
4. If no local source exists, preserve the selected template and run the reduced visual QA checklist in this skill. Do not invent a substitute Hallmark theme or external design reference.

### Shared design responsibilities

Apply the three skills in this order for visual deck work:

1. **Professional Deck Studio** owns the approved Deck Blueprint: brief, storyline, evidence framing, slide contracts, design intent, batch plan, change control, and the selected template/theme.
2. **Hallmark** owns visual intent: choose a slide-appropriate exhibit structure, avoid generic card grids and decorative filler, preserve copy honesty, and run a pre-emit critique.
3. **Huashu Design** owns HTML-first slide implementation, asset handling, rendering, editable-PPTX constraints, and export verification.

Select the exhibit and visual macrostructure from the slide's analytical question, evidence type, and action-title claim. Never force content into a preferred chart, card grid, or decorative layout merely for visual variety.

When an existing deck, template, or brand system is selected, preserve it. Apply Hallmark as a composition and quality layer rather than replacing it with a web-page theme, navigation/footer pattern, generated `tokens.css`, or `.hallmark` project log. Treat Hallmark page-only requirements as non-applicable to slide sources.

For each created or materially redesigned slide, record a concise source comment when the source format permits it, for example: `<!-- Hallmark pre-emit critique: P4 H5 E4 S5 R4 V4 · <design rationale> -->`. Score Philosophy, Hierarchy, Execution, Specificity, Restraint, and Variety from 1–5; revise the slide whenever any score is below 3.

### generate-image

Use for non-technical visual assets such as hero images, conceptual illustrations, and general-purpose infographic imagery.

1. If `generate-image` is available as a skill, use it normally.
2. If it is not available, check common local sources:
   - `~/.codex/skills/generate-image`
   - `~/.agents/skills/generate-image`
   - any user-provided local `generate-image` skill folder
3. If a local source exists, ask for approval to install or symlink it into `~/.codex/skills/generate-image` before generating or editing images.
4. If no local source exists, ask the user to provide a local path or install source. Do not invent a remote source.
5. Before generating images, check for `OPENROUTER_API_KEY` in the environment or a nearby `.env`. If missing, explain that image generation needs an OpenRouter API key.

## Template / Theme Selection

For any final artifact with visual or document formatting, determine the template or theme before creating, reviewing, or improving the output. This applies to `Create Slides`, `Create Documents / Reports`, `Review Slides`, and `Improve Slides`.

For a full-deck workflow, select the template during Deck Blueprint development and record the template path, assets, fixed components, editable-PPTX constraints, and allowed visual variations before freezing the blueprint. Template selection may follow architecture approval, but it must precede blueprint approval and showcase production.

For `Review Slides` or localized `Improve Slides` on an existing artifact, treat the artifact's current template, brand system, and visual grammar as the selected baseline unless the user explicitly requests a redesign or supplies a replacement template. Do not pause to request a template merely to review an existing deck.

If the user has not specified a template, theme, brand, or visual system, ask:

```text
Template/theme apa yang ingin digunakan? Pilih nama template lokal, path folder, URL repo GitHub, atau `default` untuk consulting-neutral.
```

The user can answer with:

- a local template name or slug, such as `phe`
- a local path to a template folder
- a GitHub repository URL containing templates
- `default`, which explicitly selects the built-in consulting-neutral visual direction

When the user provides a local template name, search these locations:

1. `~/.codex/memories/templates/<template-name>`
2. `~/.codex/memories/templates/**/manifest.json`
3. any local `professional-template-library/templates/<template-name>` folder in the current workspace or parent workspaces

When the user provides a local path, inspect that folder directly.

When the user provides a GitHub repository URL, ask for approval before cloning or fetching it. After access is available, look for:

1. `templates/<template-name>/manifest.json`
2. `templates/*/manifest.json`
3. obvious template files such as `deck/*.html`, `deck/*style_guide.md`, `report/*.docx`, or `report/*style_guide.md`

If a template is found, read only the relevant files:

- `manifest.json`, if present
- template `README.md`, if present
- the relevant format style guide, such as `deck/*style_guide.md`
- the relevant source template, such as `deck/*.html`

Use the selected template's visual rules and assets as the design baseline.

After selecting the template, use Hallmark to define or review the slide-level visual grammar: exhibit type, hierarchy, rhythm, composition, and visual restraint. Do not substitute a Hallmark catalog/custom theme for the selected template unless the user explicitly asks to redesign the visual system.

If the user explicitly selects `default`, use the built-in consulting-neutral direction: restrained palette, strong grid, executive typography, clear data exhibits, purposeful whitespace, and minimal decoration.

If the user has not selected a template/theme or `default`, do not infer a fallback and do not proceed with final artifact creation. Ask the template/theme question and wait for the user's choice.

If the user provides a template name, path, or repo that cannot be found or accessed, explain the issue and ask the user to choose another template, provide access, or explicitly select `default`. Do not silently switch to `default`.

Do not use PHE style, PHE templates, or PHE assets unless the user explicitly asks for PHE or selects the `phe` template.

## Content-First and Blueprint Freeze Loop

Require explicit content confirmation before producing any final artifact. Treat chat history, uploaded files, existing drafts, outlines, and prior assistant messages as candidate material until the user identifies or approves the source of truth.

For a new deck of five or more slides, a material full-deck restructure, or any multi-batch production, require two distinct checkpoints:

1. **Architecture approval** — Approve the brief, evidence readiness, archetype decision, narrative architecture, and title-only ghost deck.
2. **Blueprint approval** — Approve the detailed content, data, caveats, exhibit specification, design decision, speaker narrative, transitions, batch plan, and change-control record for every slide.

Do not treat architecture approval as permission to begin visual production. Begin showcase or slide implementation only when the Deck Blueprint records `Blueprint status: APPROVED — FROZEN FOR DESIGN`.

For localized work affecting fewer than five slides without changing the governing argument, preserve the existing architecture and create or update only the affected slide contracts. For non-slide documents, retain one explicit content-approval checkpoint unless a more detailed contract is required by the selected template.

Recognize approval only from clear confirmation such as `approved`, `konten sudah oke`, `lanjut pakai blueprint ini`, `gunakan content draft ini`, or an equivalent instruction. If multiple possible content sources exist, identify the intended source of truth before drafting or revising.

For the architecture checkpoint, ask:

```text
Apakah archetype, alur narasi, dan title-only ghost deck ini sudah disetujui untuk dikembangkan menjadi Deck Blueprint lengkap?
```

For the blueprint checkpoint, ask:

```text
Apakah Deck Blueprint ini sudah final dan dapat dibekukan sebagai source of truth untuk desain?
```

Loop until the applicable checkpoint is approved. Do not create final slide or document output from unapproved content unless the user explicitly requests a rough prototype or asks to bypass approval. Under that bypass:

1. Record `Approval status: bypassed for rough prototype` and `Blueprint status: PROVISIONAL`.
2. Complete a provisional Deck Blueprint before multi-slide implementation.
3. Label every artifact as a rough prototype; do not describe it as final or production-ready.
4. Run the applicable internal structure and QA checks without creating an approval pause.

## Mode Router

Choose exactly one primary mode from the user's request. If the user asks for multiple outcomes, run the modes in this order: content before slides, review before improvement.

| Mode | Use When | Output |
| --- | --- | --- |
| Create Content | User wants the deck narrative, outline, storyline, ghost deck, slide messages, or content draft | Architecture record and, for full-deck work, a detailed Deck Blueprint; no visual slide files |
| Create Slides | User wants visual slides, a deck file, HTML deck, PDF/PPTX export, or slides from explicitly approved content | HTML-first slide deck; PDF/PPTX only if requested |
| Create Documents / Reports | User wants a report, memo, one-pager, proposal, brief, or non-slide document | Final document built only from explicitly approved content |
| Review Content | User asks to review the story, logic, content, title quality, evidence, or executive narrative | Content findings and concrete rewrites |
| Review Slides | User asks to review aesthetics, layout, visual quality, typography, spacing, or polish | Aesthetic findings and prioritized fixes |
| Improve Content | User wants better storyline, action titles, executive summary, evidence framing, or ordering | Revised content with before/after where useful |
| Improve Slides | User wants visual cleanup, redesign, consistency, image treatment, infographic treatment, or export readiness | Updated visual plan or edited deck output |

## Mandatory Deck Archetype Gate

Run this gate before drafting or materially restructuring a ghost deck.

Apply the gate to:

- new decks;
- material storyline or section restructuring;
- investor, strategy, feasibility, transformation, policy, monitoring, playbook, and decision-case decks; and
- content reviews that may change the governing argument.

Do not reselect the archetype for isolated copy edits, title rewrites, visual cleanup, chart formatting, export-only work, or minor changes to one or two slides. Preserve the existing deck archetype unless the governing management question has changed.

1. Define the audience, governing management question, and decision the deck must drive.
2. Read `references/mckinsey-deck-structure-patterns.md`.
3. Select exactly one primary deck archetype based on the management question and proof sequence.
4. Borrow modules from another archetype only when necessary; keep one archetype as the backbone.
5. Convert the selected archetype's management questions into candidate action titles.
6. Include the archetype decision record with the ghost deck for content approval.

Use this decision-record format:

- Primary deck archetype:
- Governing question or decision:
- Reason for fit:
- Governing proof sequence:
- Borrowed modules, if any:
- Closest rejected alternative and reason:

When this gate applies, do not proceed to detailed slide writing or visual design until the decision record exists. For final output, present the decision record and ghost deck together for approval rather than creating a separate approval pause unless the archetype choice is genuinely ambiguous. For an explicitly requested rough prototype, record a provisional archetype decision and continue without an approval pause; clearly label the resulting content and artifact as provisional.

Do not confuse the deck archetype with Hallmark's visual macrostructure. The deck archetype controls the argument and proof sequence; Hallmark controls slide-level visual composition.

## Mandatory Deck Blueprint Gate

Run this gate after architecture approval and before any showcase, detailed visual styling, HTML implementation, or slide-batch production.

Apply the gate to:

- new decks of five or more slides;
- material full-deck or section-architecture restructuring;
- production divided into two or more batches;
- deck improvements that change the governing question, proof sequence, recommendation, or decision ask; and
- any final deck whose content, evidence, or exhibit intent is not already documented slide by slide.

Do not require a full new blueprint for export-only work, visual polish that preserves content, or isolated changes to fewer than five slides. Update only the affected slide contracts and record the local change.

Read `references/deck-blueprint-contract.md` and `references/blueprint-qa-rubric.md`. Build the blueprint from `assets/deck-blueprint-template.md` and the evidence register from `assets/evidence-register-template.csv`.

Complete the following sequence:

1. Lock the deck brief: audience, governing question, required decision, presentation setting, scope, format, template, language, data cut-off, and success criteria.
2. Build the evidence foundation: source inventory, KPI definitions, calculations, reconciliation issues, evidence status, limitations, data gaps, and permitted claims.
3. Record the selected archetype, governing proof sequence, borrowed modules, rejected alternative, and risk of narrative drift.
4. Define the governing thought, SCR or equivalent answer-led arc, supporting pillars, section questions, and executive-summary mapping.
5. Finalize the title-only ghost deck and test its horizontal logic.
6. Complete one Detailed Slide Contract for every slide, including content, data, evidence IDs, caveats, exhibit specification, design decision, speaker narrative, and transitions.
7. Record the visual grammar decision: template components, hierarchy, chart and table grammar, color meaning, evidence labels, showcase choices, and prohibited patterns.
8. Group slides into batch manifests. Default to exactly three slides per batch for multi-batch production unless the user specifies another size. Record the chosen batch size in the blueprint.
9. Create the change log and state which changes require reopening architecture or blueprint approval.
10. Run `scripts/validate_blueprint.py` with the evidence register, then apply `references/blueprint-qa-rubric.md`.
11. Obtain explicit blueprint approval and set `Blueprint status: APPROVED — FROZEN FOR DESIGN`.

Treat the frozen Deck Blueprint as the content and design-intent contract. Do not change action titles, claims, numbers, evidence status, slide order, or exhibit logic during implementation without logging and approving the change.

## Create Content

Read and apply `references/mckinsey-slide-craft-full.md`.

1. Clarify only high-impact missing details: audience, decision the deck should drive, page count, presentation context, available evidence, constraints, and language.
2. Run the Mandatory Deck Archetype Gate when its scope conditions apply.
3. State the governing thought and organize its supporting pillars with the Pyramid Principle.
4. When the archetype gate applies, build the title-only ghost deck from the selected archetype's management questions. Otherwise, preserve the existing architecture and build only the requested local content. Use SCR or an equivalent answer-led arc wherever a multi-slide story is in scope.
5. Adapt, merge, split, add, or remove pages until the ghost deck is the shortest complete argument for the audience and decision. Do not force the selected pattern onto the content.
6. When the Mandatory Deck Blueprint Gate applies, present the architecture decision record and ghost deck for architecture approval before expanding the slide bodies.
7. Build the complete Deck Blueprint from `assets/deck-blueprint-template.md`. Specify every field required by `references/deck-blueprint-contract.md`; do not leave exhibit choice, key content, data interpretation, or narrative transitions for the design batch to invent.
8. Build and reconcile the evidence register. Separate observed, calculated, provisional, scenario, assumption, candidate, hold, effective, and contextual evidence.
9. Define the visual grammar and batch plan at intent level without producing visual slide files.
10. Validate the blueprint and obtain blueprint approval. Freeze it before switching to Create Slides.
11. For localized work outside the full Blueprint Gate, complete only the affected slide contracts and immediate narrative-context check.
12. Output structured deck content and approval status. Do not create visual slide files in this mode unless the user explicitly switches to Create Slides or invokes the rough-prototype bypass.

## Create Slides

Use `hallmark` and `huashu-design`; run Dependency Bootstrap first if either is missing.

1. If approved content does not exist, run the Content-First and Blueprint Freeze Loop unless the user explicitly invokes the rough-prototype bypass.
2. For any deck within the Mandatory Deck Blueprint Gate, confirm that the blueprint is complete, validated, and marked `APPROVED — FROZEN FOR DESIGN`. Do not infer approval from a ghost deck, chat history, or partial content draft.
3. Confirm that the frozen blueprint contains the archetype decision, evidence register, Detailed Slide Contracts, visual grammar, batch plan, and change-control rules.
4. Run Template / Theme Selection if the frozen blueprint does not already identify an accessible template. Reopen blueprint approval if the selected template materially changes content capacity or exhibit feasibility.
5. Use Hallmark to implement the recorded design intent and choose the final slide-appropriate macrostructure within its approved bounds. Adapt Hallmark's design flow to slides: no website navigation, footer archetypes, browser chrome, mobile-breakpoint checks, or web-theme files unless the deliverable is actually a web artifact.
6. Default to HTML-first: the HTML deck is the source; PDF/PPTX are derivatives only when requested.
7. If the deck has five or more slides, create two visually distinct showcase slides after blueprint freeze. Use them to lock execution grammar without changing the approved content or exhibit logic.
8. Produce the deck using `references/batch-production-contract.md`. Create and validate one batch manifest before implementing each batch. Default to batches of exactly three slides unless the blueprint records a different user-approved size.
9. Compare each completed batch with its slide contracts, run content and visual QA, and verify its bridge to the preceding and following batches before continuing.
10. Use Huashu to implement, render, and visually inspect every slide. If editable PPTX is requested, follow the `huashu-design` editable-PPTX constraints from the first line of HTML.
11. Use `generate-image` only for non-technical images or general-purpose infographic visuals that materially improve the deck. Run Dependency Bootstrap first if it is missing.

## Batch Production Protocol

Read `references/batch-production-contract.md` for any multi-batch deck. Use `assets/batch-manifest-template.md` and validate every manifest with `scripts/validate_batch_manifest.py`.

For each batch:

1. Restate the batch's narrative objective, question resolved, slides, evidence dependencies, bridge in, bridge out, and approved exhibit plan.
2. Confirm that every slide contract is frozen and that required evidence is available at the recorded status.
3. Implement only the slides assigned to the batch. Do not redesign later slides or rewrite the full story opportunistically.
4. Compare the implementation against action title, content outline, numbers, caveats, exhibit logic, visual emphasis, speaker narrative, and transition.
5. Run content QA and visual QA for the batch.
6. Reread the full title chain and section transitions, not only the active batch.
7. Mark the batch `PASS` only when it complies with the blueprint and introduces no unresolved narrative drift.
8. Continue automatically to the next batch only when the user has authorized automatic continuation and the current batch passes. Otherwise present the batch for approval.

## Blueprint Change Control

Use `assets/change-log-template.md` whenever implementation reveals a required change. Do not silently repair content by changing the approved story inside HTML or PPTX.

Reopen architecture approval when changing the governing question, primary archetype, proof sequence, major section order, recommendation, or decision ask. Reopen blueprint approval when changing an action-title claim, key number, evidence status, slide order, principal exhibit logic, adding or removing a core slide, or changing a caveat that affects interpretation.

Allow implementation-level adjustments such as spacing, line breaks, column widths, or equivalent chart styling without reopening approval when they preserve the frozen content and design intent. Record material visual deviations in the batch manifest.

## Create Documents / Reports

Use this mode for reports, memos, one-pagers, proposals, briefs, or any non-slide professional document.

1. If explicitly approved content does not exist, run Content-First Creation Loop first.
2. Run Template / Theme Selection before choosing document structure or visual styling.
3. Use the explicitly approved content as the source of truth for document structure, headings, evidence, and conclusions.
4. Choose the output format from user intent or template availability, such as DOCX, Markdown, HTML, PDF, or another requested format.
5. Preserve the selected template's style rules, assets, and document conventions.
6. Before final delivery, check that the final document still matches the explicitly approved content and does not introduce unsupported claims.

## Review Content

Read and apply `references/mckinsey-slide-craft-full.md`. Evaluate:

- Do action titles tell a complete story when read in sequence?
- Does the deck lead with the answer or recommendation?
- Is the SCR arc clear?
- Does each slide make exactly one point?
- Does every exhibit support the title's claim?
- Is the executive summary a true summary of findings, not an agenda?
- Is the evidence credible, current enough for the use case, and explicit about the "so what"?

When the user asks specifically about structure, storyline architecture, or use of consulting examples, also read `references/mckinsey-deck-structure-patterns.md`. Evaluate whether the deck uses the right archetype, whether each section answers a management question, whether the analysis progresses through proof rather than repeating the same conclusion, and whether the core story is the shortest complete argument.

When reviewing the full storyline, section architecture, or governing argument, identify the current deck archetype and test whether its governing question and proof sequence still fit the required decision. For isolated title, copy, evidence, or one-to-two-slide reviews, preserve the existing architecture and do not require a full archetype assessment. Recommend an archetype change only when the deck's fundamental decision or argument has changed.

Report structural issues first, then slide-level issues, then polish. Rewrite weak titles instead of only describing the problem.

## Review Slides

Use `hallmark` for visual critique and `huashu-design` for render verification; run Dependency Bootstrap first if either is missing. Evaluate:

- selected template/theme fit; for an existing deck, use its current visual system as the baseline unless redesign is requested; otherwise ask for a template/theme first
- visual hierarchy, typography, spacing, alignment, and composition
- consistency of color, title treatment, footers, page numbers, charts, and image treatment
- data exhibit clarity and whether the visual draws attention to the main insight
- anti-AI-slop issues: generic gradients, emoji decoration, fake stats, over-carded layouts, decorative SVG imagery, filler icons, and visual clutter
- overflow, unreadable text, console errors, blank renders, and export readiness

Run Hallmark's pre-emit critique against Philosophy, Hierarchy, Execution, Specificity, Restraint, and Variety. Flag over-carded layouts, invented metrics, decorative filler, fake UI chrome, unpurposeful gradients, and visual structures that conflict with the selected template. Treat Hallmark's web-only requirements as non-applicable unless reviewing a web-based deliverable.

Prioritize issues that affect executive comprehension before minor polish.

## Improve Modes

For improvement requests, separate findings and edits into `Content` and `Slides/Aesthetic`.

- Improve Content: preserve the existing archetype for localized improvements; rerun the Mandatory Deck Archetype Gate only when the requested change materially alters the governing question, proof sequence, or section architecture. For full-deck or multi-batch changes, revise and reapprove the Deck Blueprint before implementation. Then rewrite action titles, reorder slides, sharpen the executive summary, split or merge overloaded slides, and strengthen evidence framing.
- Improve Slides: run Template / Theme Selection if no template/theme is set; use Hallmark to establish or repair the visual grammar and anti-slop discipline; then use Huashu to improve hierarchy, simplify crowded slides, align charts/tables, improve image use, render, and prepare the requested export. Preserve the frozen blueprint unless the user explicitly authorizes content changes; route discovered content defects through Blueprint Change Control.

When a change is important, show before/after pairs for titles, ordering, or visual direction.

## QA Gates

Before calling the work complete, run only the gates applicable to the active mode and produced artifact. Do not block completion on an irrelevant gate.

- **Content QA** — Apply to `Create Content`, `Review Content`, `Improve Content`, and the approved or provisional content underlying a final artifact. For full-deck work, confirm the ghost deck is the shortest complete argument, the action-title story passes, one-message-per-slide passes, the executive summary is recommendation-led, evidence supports claims, and every slide answers "so what?" For localized work, test only the affected content and its immediate narrative context.
- **Archetype QA** — Apply only when the Mandatory Deck Archetype Gate applies. Confirm one primary archetype is named; its governing question matches the required decision; its proof sequence drives the ghost deck; borrowed modules are explicit and limited; and the deck does not become a frankendeck. Allow a clearly marked provisional record for a rough prototype.
- **Blueprint QA** — Apply when the Mandatory Deck Blueprint Gate applies. Confirm that the brief, evidence foundation, archetype, narrative architecture, ghost deck, Detailed Slide Contracts, visual grammar, batch plan, and change-control rules are complete. Run `scripts/validate_blueprint.py`, reconcile it with the evidence register, apply `references/blueprint-qa-rubric.md`, and require `APPROVED — FROZEN FOR DESIGN` before final visual production.
- **Batch QA** — Apply to every multi-batch production. Confirm exact batch size, frozen slide contracts, evidence readiness, narrative objective, bridge in and out, content fidelity, visual fidelity, full title-chain continuity, and absence of unlogged changes. Validate the batch manifest before marking the batch `PASS`.
- **Slide QA** — Apply to `Create Slides`, `Review Slides`, and `Improve Slides`. Confirm template fidelity, Hallmark scores of at least 3 on all six axes, truthful copy, content-appropriate exhibits, readable text, clear hierarchy, consistent design, and no invented metrics, generic card grids, incoherent overlap, or decorative filler.
- **Document QA** — Apply to `Create Documents / Reports`. Confirm fidelity to approved or explicitly provisional content, template consistency, heading and evidence integrity, readable formatting, working links where applicable, and no unsupported claims.
- **HTML QA** — Apply only when HTML slide or document output is created or changed. Render the artifact, capture screenshots, and check console errors.
- **Export QA** — Apply only when PDF/PPTX or another derivative is requested or changed. Verify the exported artifact opens correctly, matches the source, and preserves the required editability constraints.

## Image Use

Use `generate-image` for:

- hero imagery
- conceptual images
- polished general-purpose presentation visuals
- non-technical infographic imagery
- image edits

Do not use `generate-image` for technical diagrams, process flowcharts, system architecture, scientific schematics, or charts requiring exact data. Use HTML, charting, or a more specific diagram skill instead.

## Common Defaults

- Language follows the user's prompt.
- If no format is specified for visual slides, produce HTML-first.
- For full-deck or multi-batch production, create and freeze a validated Deck Blueprint before showcase or visual implementation.
- Default multi-batch production to exactly three slides per batch unless the user approves another size.
- If no template/theme is specified for any final artifact, ask Template / Theme Selection and wait for the user to choose a template/theme or explicitly select `default`.
- Do not use a universal default archetype. Select the archetype from the governing management question and proof sequence, not from the topic, industry, audience label, or visual style.
- Do not use consulting-neutral unless the user explicitly selects `default`.
- If the user asks for content only, do not create slide files.
- If the user asks for any final artifact from weak, missing, candidate, ambiguous, or unapproved content, run the Content-First and Blueprint Freeze Loop first unless the documented rough-prototype bypass applies.
- Do not assume which content becomes the document or slide source; require explicit user confirmation of the source of truth before creating final output.
- Do not let an active design batch invent content, redefine evidence, or alter the governing narrative. Route material changes through Blueprint Change Control.
