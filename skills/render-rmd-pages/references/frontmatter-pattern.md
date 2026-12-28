# R Markdown Rendering & Frontmatter Reference

## 1. Why Pre-Render `.Rmd` to Base64 `.md`

- GitHub Pages' default Jekyll builder does not run R or `knitr`.
- Setting `knitr::opts_knit$set(upload.fun = knitr::image_uri)` encodes static plots (`ggplot2`, base R, `igraph`, `lattice`) directly as `data:image/png;base64,...` URIs so no `figure/` or `*_files/` folders clutter Git.
- Rendering to Jekyll `.md` with YAML frontmatter preserves the Just-the-Docs sidebar, breadcrumbs, and search bar.
- For interactive JS widgets (`visNetwork`, `plotly`, `leaflet`), pass `--html-widget` (or `html_widget=TRUE` in CSV) to emit a standalone `self_contained = TRUE` `.html` file paired with a themed `.md` page linking to it.

## 2. Batch Manifest CSV Schema (`rmd_manifest.csv`)

Store a lightweight manifest in the target repository (never hardcode repo paths inside the skill script):

```csv
path,title,parent,grand_parent,nav_order,html_widget
R/analyze/correlate.Rmd,Correlation Analysis,Analyze Data,R Language,1,FALSE
R/visualize/network_visNetwork.Rmd,visNetwork Interactive Visualization,Visualize Data,R Language,4,TRUE
```

- Required column: `path`.
- Optional columns: `title` (defaults to YAML title or filename), `parent`, `grand_parent`, `nav_order`, `html_widget` (`TRUE`/`FALSE`).

## 3. Navigation Checklist

- Each subfolder `README.md` must declare `has_children: true`.
- Keep Just-the-Docs hierarchy to at most 3 levels (`grand_parent` → `parent` → page).
- Link to rendered `.md` pages (not `.Rmd`) in `README.md` indexes.
