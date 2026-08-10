---
name: professional-deck-studio
description: This skill should be used when creating, reviewing, or improving professional deck content, slides, investor and fundraising pitch decks, investment cases, reports, memos, one-pagers, proposals, or consulting-style executive documents, including storyline, Hallmark-led design review, and Huashu-led slide production.
---

# Professional Deck Studio

Comprehensive workflow for professional decks. This skill contains the full McKinsey-style content methodology as a bundled reference and bootstraps visual/image dependencies when they are missing.

## Bundled Content Method

For content work, read `references/mckinsey-slide-craft-full.md`. It is the full integrated McKinsey Slide Craft method and is the source of truth for deck content, storyline, SCR, Pyramid Principle, action titles, evidence framing, and content QA.

For deck architecture work, also read `references/mckinsey-deck-structure-patterns.md` when creating or restructuring a ghost deck, comparing a deck with consulting examples, or selecting an evidence-backed storyline archetype. Treat the archetypes as adaptive patterns under the bundled content method, never as fixed page templates.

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

1. **Professional Deck Studio** owns storyline, evidence framing, content approval, and the selected template/theme.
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

## Content-First Creation Loop

For any final document creation request, the user must explicitly confirm the content before producing the final artifact. This applies to decks, slides, reports, memos, one-pagers, proposals, briefs, and any other professional document.

Do not assume any content is approved. Chat history, uploaded files, existing drafts, outlines, previous assistant messages, or the latest available content are only candidate source material until the user explicitly approves what should become the source of truth.

Content is approved only when the user clearly confirms it, for example:

- `approved`
- `konten sudah oke`
- `lanjut pakai konten ini`
- `gunakan content draft ini`
- another explicit instruction with the same meaning

If there are multiple possible content sources, ask which one should be the source of truth before drafting or revising. If the user asks to create a final artifact and explicitly approved content does not already exist, run `Create Content` first. After drafting the content, ask:

```text
Apakah konten ini sudah baik untuk dilanjutkan ke pembuatan dokumen, atau perlu disesuaikan?
```

Loop until the user confirms the content is good:

1. Create the content draft using the bundled McKinsey-style content method.
2. Ask whether the content is approved or needs adjustment.
3. If the user requests changes, revise the content and ask again.
4. Proceed to slides, report, memo, one-pager, proposal, or other document creation only after the user confirms the content is good.

Do not create final slide/document output from unapproved content unless the user explicitly says to skip content approval or asks for a rough prototype. If bypassing approval:

1. Record `Approval status: bypassed for rough prototype`.
2. Label the output as a rough prototype and do not describe it as final or production-ready.
3. Run required internal structure and QA checks without creating an approval pause.
4. Treat archetype and content decisions as provisional assumptions until the user approves them.

## Mode Router

Choose exactly one primary mode from the user's request. If the user asks for multiple outcomes, run the modes in this order: content before slides, review before improvement.

| Mode | Use When | Output |
| --- | --- | --- |
| Create Content | User wants the deck narrative, outline, storyline, ghost deck, slide messages, or content draft | Structured deck content only; no visual slide files |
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

## Create Content

Read and apply `references/mckinsey-slide-craft-full.md`.

1. Clarify only high-impact missing details: audience, decision the deck should drive, page count, presentation context, available evidence, constraints, and language.
2. Run the Mandatory Deck Archetype Gate when its scope conditions apply.
3. State the governing thought and organize its supporting pillars with the Pyramid Principle.
4. When the archetype gate applies, build the title-only ghost deck from the selected archetype's management questions. Otherwise, preserve the existing architecture and build only the requested local content. Use SCR or an equivalent answer-led arc wherever a multi-slide story is in scope.
5. Adapt, merge, split, add, or remove pages until the ghost deck is the shortest complete argument for the audience and decision. Do not force the selected pattern onto the content.
6. For each slide, specify:
   - action title as a complete sentence
   - one message the slide proves
   - storyline role or section question it answers
   - suggested exhibit type
   - required evidence/source
   - speaker intent
7. When the archetype gate applies, present its decision record with the ghost deck for content approval. Otherwise, present only the requested content or scoped ghost deck. Skip the approval pause only under the documented rough-prototype bypass.
8. Output structured deck content. Do not create visual slide files in this mode unless the user explicitly switches to Create Slides.

## Create Slides

Use `hallmark` and `huashu-design`; run Dependency Bootstrap first if either is missing.

1. If explicitly approved content does not exist, run Content-First Creation Loop first unless the user has explicitly invoked the rough-prototype bypass.
2. For a new deck or material restructure, confirm that final-output content approval includes an archetype decision record. If it does not, run the Mandatory Deck Archetype Gate and obtain content approval before final visual work. Under the rough-prototype bypass, create a provisional archetype decision record and continue without approval.
3. Run Template / Theme Selection before deciding visual grammar.
4. Use Hallmark to choose a slide-appropriate macrostructure and exhibit form from the action-title claim, analytical question, and available evidence before implementation. Adapt Hallmark's design flow to slides: no website navigation, footer archetypes, browser chrome, mobile-breakpoint checks, or web-theme files unless the requested deliverable is actually a web artifact.
5. Default to HTML-first: the HTML deck is the source; PDF/PPTX are derivatives only when requested.
6. If the deck has 5 or more slides, create 2 visually distinct showcase slides first to lock the visual grammar before producing the full deck. Use Hallmark to ensure they establish variety without breaking the selected template.
7. Use Huashu to implement, render, and visually inspect every slide. If editable PPTX is requested, follow the `huashu-design` editable-PPTX constraints from the first line of HTML.
8. Use `generate-image` only for non-technical images or general-purpose infographic visuals that materially improve the deck. Run Dependency Bootstrap first if it is missing.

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

- Improve Content: preserve the existing archetype for localized improvements; rerun the Mandatory Deck Archetype Gate only when the requested change materially alters the governing question, proof sequence, or section architecture; then rewrite action titles, reorder slides, sharpen the executive summary, split or merge overloaded slides, and strengthen evidence framing.
- Improve Slides: run Template / Theme Selection if no template/theme is set; use Hallmark to establish or repair the visual grammar and anti-slop discipline; then use Huashu to improve hierarchy, simplify crowded slides, align charts/tables, improve image use, render, and prepare the requested export.

When a change is important, show before/after pairs for titles, ordering, or visual direction.

## QA Gates

Before calling the work complete, run only the gates applicable to the active mode and produced artifact. Do not block completion on an irrelevant gate.

- **Content QA** — Apply to `Create Content`, `Review Content`, `Improve Content`, and the approved or provisional content underlying a final artifact. For full-deck work, confirm the ghost deck is the shortest complete argument, the action-title story passes, one-message-per-slide passes, the executive summary is recommendation-led, evidence supports claims, and every slide answers "so what?" For localized work, test only the affected content and its immediate narrative context.
- **Archetype QA** — Apply only when the Mandatory Deck Archetype Gate applies. Confirm one primary archetype is named; its governing question matches the required decision; its proof sequence drives the ghost deck; borrowed modules are explicit and limited; and the deck does not become a frankendeck. Allow a clearly marked provisional record for a rough prototype.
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
- If no template/theme is specified for any final artifact, ask Template / Theme Selection and wait for the user to choose a template/theme or explicitly select `default`.
- Do not use a universal default archetype. Select the archetype from the governing management question and proof sequence, not from the topic, industry, audience label, or visual style.
- Do not use consulting-neutral unless the user explicitly selects `default`.
- If the user asks for content only, do not create slide files.
- If the user asks for any final artifact from weak, missing, candidate, ambiguous, or unapproved content, run Content-First Creation Loop first unless the documented rough-prototype bypass applies.
- Do not assume which content becomes the document or slide source; require explicit user confirmation of the source of truth before creating final output.
