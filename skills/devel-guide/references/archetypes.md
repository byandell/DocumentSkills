# Developer Guide Archetype Blueprints

Distilled directory layouts, placement conventions, and core sections by repository archetype. Keep `DEVELOPER.md` complementary to `README.md` (end-user quick start) and `AGENTS.md` (concise AI agent rules).

## 1. R Package (Vignette-Based)

- **Primary home**: `vignettes/DeveloperGuide.Rmd` (or `.qmd`) + optional `vignettes/devel/<module>.Rmd` sub-guides, plus a brief root `DEVELOPER.md` pointing to them if helpful.
- **Directory layout**:
  ```text
  my_package/
  ├── DESCRIPTION / NAMESPACE
  ├── R/                          # Source files grouped by role
  ├── vignettes/
  │   ├── DeveloperGuide.Rmd      # Master architecture index
  │   └── devel/<module>.Rmd      # Sub-module reactive/data details
  └── _pkgdown.yml                # Register developer articles
  ```
- **Core sections**: Package architecture & entrypoints, `R/` file index grouped by category (I/O, modeling, plotting, Shiny UI/server), reactive/data-flow Mermaid diagram, defensive checks, and verification (`devtools::check()`, `devtools::build_vignettes()`, `pkgdown::build_site()`).

## 2. Python Project

- **Primary home**: Root `DEVELOPER.md` + optional `docs/devel/python.md` and `<pkg>/README.md`.
- **Directory layout**:
  ```text
  my_project/
  ├── DEVELOPER.md                # Root architecture & extension guide
  ├── pyproject.toml              # Build backend, deps, ruff/pytest config
  ├── src/<pkg>/ (or <pkg>/)      # Importable source + package README.md
  ├── tests/                      # pytest suite
  └── docs/devel/                 # Environment setup & deep dives
  ```
- **Core sections**: Directory & module map, class/function interfaces & data pipelines, environment setup (`.venv`/`uv`/`conda`), test & lint commands (`pytest`, `ruff`), type-annotation & docstring conventions, and how to add new modules/plugins.

## 3. Documentation Site (Jekyll / Quarto / MkDocs)

- **Primary home**: Root `DEVELOPER.md` (or `guides.md` if already established; add `nav_exclude: true` in Jekyll frontmatter if excluded from sidebar).
- **Core sections**: Site folder hierarchy, config entrypoints (`_config.yml`, `_quarto.yml`), frontmatter & navigation conventions (`title`, `parent`, `grand_parent`, `nav_order`), local build/preview commands (`quarto render`, `bundle exec jekyll build`), and link/asset hygiene checks.

## 4. Hybrid R & Python Project

- **Dual-housing strategy**:
  1. **Root `DEVELOPER.md`**: Shared architecture, cross-language boundaries (e.g., R Shiny modules vs. Python `@module.ui`/`@module.server`, `rpy2` or CSV/Parquet exchange), setup (`devtools::load_all()` + `pip install -e .`), and port/build rules.
  2. **R sub-guide**: `vignettes/DeveloperGuide.Rmd` (R S3/S4 objects, reactive flow, `pkgdown`).
  3. **Python sub-guide**: `docs/devel/python.md` (for rendered site) and `<pkg>/README.md` (in-source reference).
  4. **Site navbar**: Register all guides in `_quarto.yml` under a Developer Guides menu if a Quarto site exists.

## 5. Standard `DEVELOPER.md` Section Skeleton

```markdown
# Developer Guide — <Project Name>

Brief scope statement (link to `README.md` for usage and `AGENTS.md` for AI rules).

## Architecture Overview
High-level components + optional Mermaid `flowchart TD` diagram.

## Module & File Map
Table mapping folders/files to responsibilities and entrypoints.

## Data Flow & Key Conventions
Inputs, outputs, state/reactivity boundaries, and defensive invariants.

## Local Setup & Verification
Exact commands to install dev dependencies, build docs, and run tests.

## Extending the Project
Concrete checklist for adding a new module, dataset, or page.
```
