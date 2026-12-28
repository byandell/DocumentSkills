---
name: render-rmd-pages
description: >-
  Pre-render R Markdown (.Rmd) tutorials into self-contained Jekyll/Just-the-Docs
  Markdown (.md) pages with base64-encoded plots (zero figure/ or *_files/
  folders) and optional standalone interactive HTML widgets for GitHub Pages.
  Use when the user asks to render .Rmd files for GitHub Pages or Jekyll.
---

# Render R Markdown to GitHub Pages

## Execution Scope

- **Self-contained**: Resolve `<skill-dir>` as the directory containing this `SKILL.md`. Use only this `SKILL.md`, `<skill-dir>/scripts/render_rmd.R`, `<skill-dir>/references/frontmatter-pattern.md`, and files inside the active repository.
- Do **not** inspect sibling repositories, scan `..`, or fetch external URLs.

## Steps

1. **Identify Target `.Rmd` Files & Navigation Metadata**:
   - Inspect target `.Rmd` files, parent folder `README.md` (`has_children: true`), and any existing manifest CSV or Jekyll frontmatter (`title`, `parent`, `grand_parent`, `nav_order`).
   - Read `<skill-dir>/references/frontmatter-pattern.md` for CSV manifest schema and interactive HTML widget handling.
2. **Render via Bundled `render_rmd.R`**:
   - Single file:
     `Rscript <skill-dir>/scripts/render_rmd.R --file path/to/doc.Rmd --title "My Title" --parent "Section"`
   - Directory scan:
     `Rscript <skill-dir>/scripts/render_rmd.R --dir R/ --parent "R Tutorials"`
   - Batch manifest CSV:
     `Rscript <skill-dir>/scripts/render_rmd.R --manifest rmd_manifest.csv`
   - Pass `--html-widget` (or `html_widget=TRUE` in manifest) for interactive JS widgets (`visNetwork`, `plotly`, `leaflet`) so a self-contained `.html` companion is rendered alongside the `.md` page.
3. **Update Folder Navigation Links**:
   - Confirm parent folder `README.md` files have `has_children: true` and link to the rendered `.md` files (not raw `.Rmd`).

## Verification

- Confirm `Rscript` exits `0`, each rendered `.md` has valid YAML frontmatter and a single `# H1` heading, plots are inlined as `data:image/...;base64,`, and no stray `figure/` or `*_files/` directories remain.

## Further Reading (Human Reference — Do Not Fetch)

- [Render R Markdown to GitHub Pages](https://byandell.github.io/DocumentTools/AI/prompts/render_rmd/)
