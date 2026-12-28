# Quarto + Shinylive Gallery Deployment Blueprint

## 1. Directory Layouts

- **Option A (`./demos/`, recommended for GH Actions)**: `_quarto.yml` (`output-dir: _site`), `demos/_metadata.yml`, `demos/index.qmd`, `demos/*.qmd` (use `../` for root assets).
- **Option B (`./docs/demos/`, for `/docs` branch publishing)**: `docs/demos/_metadata.yml`, `docs/demos/index.qmd`, `docs/demos/*.qmd` (use `../../` for root assets).

## 2. Shared Settings (`demos/_metadata.yml`)

```yaml
engine: knitr
toc: false
page-layout: full
filters:
  - shinylive
```

## 3. Listing Grid (`demos/index.qmd`)

```yaml
---
title: "Demos Gallery"
toc: false
listing:
  contents:
    - r_app.qmd
    - python_app.qmd
  type: grid
  categories: true
  image-height: 180px
---
```

Prevent card thumbnail cropping in `styles.css`:

```css
.quarto-grid-item .card-img-top img,
.quarto-grid-item .thumbnail-image {
  object-fit: contain !important;
  background-color: #f8f9fa;
}
```

## 4. `{shinylive-r}` & `{shinylive-python}` Chunks

- Use `#| standalone: true`, `#| viewerHeight: 500`, and `#| components: [viewer]` (gallery view) or `[editor, viewer]` (live code editor).
- **R (`{shinylive-r}`)**: Strip all `^#'` roxygen lines (use `!grepl("^\\s*#'", lines)` in R—never `!grep(...)`) before inlining module code.
- **Python (`{shinylive-python}`)**: Declare pure-Python dependencies in `## file: requirements.txt` and virtual modules with `## file: module.py` / `## file: app.py`.
- **Local preview**: Service workers require HTTP (`quarto preview` or `python3 -m http.server 8000`), never `file://`.

## 5. `.gitignore` (Keep 70 MB+ WASM Bundles Out of Git)

```gitignore
_site/
_extensions/
.quarto/
site_libs/
demos/*.html
docs/demos/*.html
```

## 6. GitHub Actions Workflow (`.github/workflows/deploy.yml`)

Key steps (with `permissions: { contents: read, pages: write, id-token: write }`):
1. `actions/checkout@v4`
2. `r-lib/actions/setup-r@v2` (`use-public-rspm: true`) + install R packages (`rmarkdown`, `knitr`, `shinylive`, `bslib`, `shiny`, etc.)
3. `quarto-dev/quarto-actions/setup@v2` + `quarto add --no-prompt quarto-ext/shinylive`
4. *(If Python demos)* `actions/setup-python@v5` + `pip install shinylive ...`
5. `quarto render .` and `touch _site/.nojekyll`
6. `actions/configure-pages@v5`, `actions/upload-pages-artifact@v3` (`path: '_site'`), `actions/deploy-pages@v4`.

## 7. Local R Console Showcase Alternative

```r
shiny::runApp("inst/app_folder", display.mode = "showcase")
```
(Add `DisplayMode: Showcase` to `inst/app_folder/DESCRIPTION`.)
