---
name: quarto-slides
description: >-
  Create, update, and validate Quarto RevealJS slide decks (using custom.scss)
  or R-pipeline PowerPoint (.pptx) decks. Use when the user asks to build,
  revise, style, render, or export Quarto presentations.
---

# Quarto Slide Decks (RevealJS & PowerPoint)

## Execution Scope

- **Self-contained**: Use only this `SKILL.md`, its bundled theme `assets/custom.scss`, `references/deck-template.qmd`, and files in the active repository. Resolve `<skill-dir>` as the directory containing this `SKILL.md`; do **not** search parent directories, inspect sibling repositories, or fetch the companion guide URL below. If the target repository lacks a `custom.scss` beside its `.qmd` deck, copy `<skill-dir>/assets/custom.scss` into the deck's folder.

## Steps (RevealJS Slide Decks)

1. **YAML Header & Navigation**:
   - Read `references/deck-template.qmd` for the starter skeleton.
   - Configure `format: revealjs:` with `theme: [default, custom.scss]`, `slide-number: true`, `show-slide-number: all`, `embed-resources: true`, `history: false`, and a concise `footer:` (e.g., `"<Deck Title>"`, or a relative back-link if part of a larger site).
   - Do not enable chalkboard plugins when using `embed-resources: true`.
2. **Slide Structure & Layout**:
   - Include a Slide 2 Table of Contents whose `#anchor` links match every top-level `# Section` heading (`{background-color="#e0f2fe"}` or deck palette).
   - Use `{.compact-slide}` and two-column (`::: {.columns}`) or 2×2 callout/card layouts for dense slides to prevent overflow or SVG clipping.
   - Link external high-resolution figures by URL when available instead of committing large binaries.
3. **Render & Verify**:
   - Run `quarto render <deck>.qmd` and confirm exit code `0`.
   - Verify Slide 2 TOC anchors match the rendered `section id="..."` attributes in `<deck>.html`.
   - Verify all relative links point to valid targets.
4. **Optional PDF Export**:
   - Export via headless Chrome against `file://$(pwd)/<deck>.html?print-pdf` (11" × 8.5" landscape) or browser Print → Save as PDF with *Background graphics* enabled.

## Steps (Automated `.pptx` from R Pipelines)

- Generate PNG figures from the R pipeline first, then author a `.qmd` with `format: pptx`, a title slide, a TOC slide, and one figure/caption per slide, and verify with `quarto render <deck>.qmd`.

## Further Reading (Human Reference — Do Not Fetch)

- [Quarto Slide Decks](https://byandell.github.io/DocumentTools/AI/prompts/quarto/)
