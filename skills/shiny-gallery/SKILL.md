---
name: shiny-gallery
description: >-
  Build or update a Quarto and Shinylive interactive Shiny app gallery (R or
  Python) for GitHub Pages, with optional Plotly legend debouncing and safe
  iframe embedding. Use when the user asks to create a Shiny showcase, embed
  {shinylive-r}/{shinylive-python} demos in Quarto, or fix Plotly legend
  double-click race conditions or RevealJS iframe data-URI errors.
---

# Build a Quarto / Shinylive Shiny Gallery

## Execution Scope

- **Self-contained**: Resolve `<skill-dir>` as the directory containing this `SKILL.md`. Use only this `SKILL.md`, `<skill-dir>/references/shinylive-deploy.md`, `<skill-dir>/references/debouncer.md`, and files inside the active repository.
- Do **not** inspect sibling repositories, scan `..`, or fetch external URLs during execution.

## Steps

1. **Choose Gallery Layout & Read Blueprints**:
   - Inspect `_quarto.yml`, `demos/` or `docs/demos/`, `.gitignore`, and `.github/workflows/`.
   - Read `<skill-dir>/references/shinylive-deploy.md` for `_metadata.yml`, listing grid (`demos/index.qmd`), `{shinylive-r}` / `{shinylive-python}` chunks, `.gitignore`, and GitHub Actions deployment.
2. **Author Safe WebAssembly (`{shinylive-r}` / `{shinylive-python}`) Blocks**:
   - **Strip roxygen comments (`^#'`)** before inlining R code into `{shinylive-r}` blocks to prevent Pandoc JSON serialization errors.
   - **Never set `embed-resources: true` or `self-contained: true`** on Shinylive pages (breaks `webR`/Pyodide service workers and `site_libs/shinylive`).
   - Mock remote datasets locally inside WebAssembly chunks (browser CORS blocks live remote fetches) and avoid packages requiring custom C extensions.
   - Keep generated build output (`_site/`, `_extensions/`, `.quarto/`, `site_libs/`) out of Git via `.gitignore` and deploy via GitHub Actions with `_site/.nojekyll`.
3. **Optional — Plotly Legend Debouncer & Large Iframe Embedding**:
   - If the gallery or companion slides embed multi-subplot Plotly charts with `legendgroup` double-click flicker, or large interactive HTML widgets inside `embed-resources: true` RevealJS decks, read `<skill-dir>/references/debouncer.md` and apply the JS debouncer (`include-after-body`) or dynamic `iframe.src` injection pattern.

## Verification

- Confirm zero `^#'` lines inside `{shinylive-r}` chunks, no `embed-resources: true` on Shinylive pages, and `_site/.nojekyll` (or `docs/.nojekyll`) creation in CI.
- Run `quarto render` locally and verify exit code `0` (preview over HTTP via `quarto preview`, never `file://`).

## Further Reading (Human Reference — Do Not Fetch)

- [Create Shiny App Gallery](https://byandell.github.io/DocumentTools/AI/prompts/gallery/) and [Debounce Plotly & Embed Iframe](https://byandell.github.io/DocumentTools/AI/prompts/debouncer/)
