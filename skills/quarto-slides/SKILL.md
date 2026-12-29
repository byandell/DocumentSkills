---
name: quarto-slides
description: >-
  Create, update, and validate Quarto RevealJS slide decks (using custom.scss),
  distill a source PDF into a staged slide deck with cropped figures, or build
  R-pipeline PowerPoint (.pptx) decks. Use when the user asks to build, revise,
  style, render, or export Quarto presentations, or convert a PDF into slides.
---

# Quarto Slide Decks (RevealJS, PDF-to-Slides & PowerPoint)

## Execution Scope

- **Self-contained**: Use only this `SKILL.md`, its bundled theme `assets/custom.scss`, `references/deck-template.qmd`, `references/pdf-to-slides.md`, and files in the active repository. Resolve `<skill-dir>` as the directory containing this `SKILL.md`; do **not** search parent directories, inspect sibling repositories, or fetch the companion guide URL below. If the target repository lacks a `custom.scss` beside its `.qmd` deck, copy `<skill-dir>/assets/custom.scss` into the deck's folder.

## Steps (Source PDF Front-End — When Input Is a PDF)

1. Read `<skill-dir>/references/pdf-to-slides.md` for extraction, cropping, and image-layout recipes.
2. Extract page-indexed text, bookmarks/outline, and figure captions from the source PDF before drafting.
3. Propose a **staged plan broken into stages based on the PDF's main sections** (12–20 slides, 4–5 `# Section` dividers) before authoring `<deck>.qmd`.
4. Render selected figure pages at 180–200 DPI, rotate/crop cleanly into `<output-dir>/images/fig<NN>_<slug>.png`, and visually verify every cropped PNG.

## Steps (RevealJS Slide Decks)

1. **YAML Header & Navigation**:
   - Read `<skill-dir>/references/deck-template.qmd` for the starter skeleton.
   - Configure `format: revealjs:` with `theme: [default, custom.scss]`, `slide-number: true`, `show-slide-number: all`, `embed-resources: true`, `history: false`, and a concise `footer:` (e.g., `"<Deck Title>"`, or a relative back-link if part of a larger site).
   - Do not enable chalkboard plugins when using `embed-resources: true`.
2. **Slide Structure & Layout**:
   - Include a Slide 2 Table of Contents (`## Outline {#outline}`) whose `#anchor` links match every top-level `# Section` heading (`{background-color="#e0f2fe"}` or deck palette).
   - Use `{.compact-slide}` and two-column (`::: {.columns}`) or 2×2 callout/card layouts for dense slides to prevent overflow or SVG clipping; constrain cropped PDF figures with `max-height: 360px`–`450px` and `object-fit: contain`.
   - Link external high-resolution figures by URL when available instead of committing large binaries.
3. **Render & Verify**:
   - Run `quarto render <deck>.qmd` and confirm exit code `0`.
   - Verify Slide 2 TOC anchors match the rendered `section id="..."` attributes in `<deck>.html`, and all relative links point to valid targets.
4. **Optional PDF Export & Visual QA**:
   - Export via headless Chrome (`--headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=10000`) against `file://$(pwd)/<deck>.html?print-pdf` (11" × 8.5" landscape) or browser Print → Save as PDF with *Background graphics* enabled, then visually inspect pages for overflow or clipping.

## Steps (Automated `.pptx` from R Pipelines)

- Generate PNG figures from the R pipeline first, then author a `.qmd` with `format: pptx`, a title slide, a TOC slide, and one figure/caption per slide, and verify with `quarto render <deck>.qmd`.

## Further Reading (Human Reference — Do Not Fetch)

- [Quarto Slide Decks](https://byandell.github.io/DocumentTools/AI/prompts/quarto/)
