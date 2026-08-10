# Professional Deck Studio Skill

Production-ready Codex workflow for creating, reviewing, and improving professional decks, investor and fundraising materials, consulting-style presentations, reports, memos, proposals, and executive documents.

## What It Includes

- Integrated McKinsey-style content methodology with SCR, Pyramid Principle, action titles, and evidence-led exhibits.
- Mandatory, evidence-backed deck archetype selection for new decks and material storyline restructuring.
- Content-first approval workflow with an explicitly labelled rough-prototype bypass.
- Hallmark-led visual grammar and anti-AI-slop review.
- Huashu-led HTML-first slide production, rendering, editable-PPTX constraints, and export verification.
- Mode-aware QA for content, archetype, slides, documents, HTML, and derivative exports.
- Dependency bootstrap for `hallmark`, `huashu-design`, and `generate-image`.

## Install

```bash
npx skills add https://github.com/Revino25/professional-deck-studio-skill
```

If your installer expects a specific path, install the skill folder:

```bash
npx skills add https://github.com/Revino25/professional-deck-studio-skill/tree/main/professional-deck-studio
```

## Skill Folder

The installable skill is in:

```text
professional-deck-studio/
```

## Optional Dependencies

For full slide production and image generation capabilities, users should also have:

- `hallmark`
- `huashu-design`
- `generate-image`
- `OPENROUTER_API_KEY` configured when generating images

The skill includes bootstrap instructions for those dependencies.
