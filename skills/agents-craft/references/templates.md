# CRAFT `AGENTS.md` Archetype Templates

Distilled drop-in templates for `agents-craft`. Keep project `AGENTS.md` concise (~20–35 lines) and do not duplicate universal rules already in `~/.agents/AGENTS.md`.

## 1. Pure R Package / Shiny App

```markdown
# AGENTS.md — <package_name>

## Context
- **Repository**: <package_name> — <description>
- **Key Directories**: `R/` (functions and Shiny modules), `man/` (roxygen documentation), `tests/testthat/`, `inst/` (Shiny apps / vignettes / data)

## Role
Act as an expert R package developer, bioinformatician, and Shiny systems architect.

## Action & Verification
- Run local check: `devtools::document()`, `devtools::test()`, `devtools::check()`.
- Shiny reactivity: Test server logic modularly or with `shiny::testServer()`.
- Never edit files in `man/` directly; always update roxygen tags in `R/`.

## Format & Conventions
- Modular Shiny structure (`bslib` for UI, `moduleServer` for server logic).
- Explicit package namespacing (`pkg::func()`) across all exported and internal functions.

## Tone & Collaboration
- Concise, precise, complete drop-in replacement code. Run tests before declaring complete.
```

## 2. Pure Python / Geospatial Package

```markdown
# AGENTS.md — <package_name>

## Context
- **Repository**: <package_name> — Python library and workflows for <domain>
- **Key Directories**: `src/` (or `<pkg>/`), `tests/`, `notebooks/`, `docs/`
- **Environment**: Active Python virtual environment (`.venv` / `conda` / `uv`)

## Role
Act as a scientific Python developer and geospatial data engineer.

## Action & Verification
- Run tests: `pytest`
- Run linting/formatting: `ruff check` / `mypy`
- Ensure notebooks execute cleanly from top to bottom with relative data paths.

## Format & Conventions
- Modern Python type hints (`str | None`, `list[int]`, `dict[str, Any]`).
- NumPy or Google-style docstrings on all exported functions/classes.

## Tone & Collaboration
- Concise, clear, and actionable. Provide verified diffs.
```

## 3. Dual R + Python Polyglot Repository

```markdown
# AGENTS.md — <project_name>

## Context
- **Repository**: <project_name> — Polyglot R and Python project for <domain>
- **Layout**: `R/` (R functions and Shiny apps), `python/` (Python modules and Shiny for Python), `data/`, `docs/`

## Role
Act as a polyglot scientific software engineer proficient in both R and Python data ecosystems.

## Action & Verification
- **R Verification**: `devtools::test()` or `Rscript -e "source('...')"`
- **Python Verification**: `pytest python/tests`
- Maintain clean modular separation between R and Python submodules.

## Format & Conventions
- Apply global R guidelines to `R/` and global Python guidelines to `python/`.
- Cross-language data exchanges must use open standard formats (Parquet, CSV, GeoJSON).

## Tone & Collaboration
- Direct and concise. Verify both language pipelines when modifying shared data workflows.
```

## 4. Documentation & Web Publishing Site

```markdown
---
title: "AGENTS.md — <site_name>"
nav_exclude: true
---

# AGENTS.md — <site_name>

## Context
- **Repository**: Documentation site published via GitHub Pages
- **Key Directories**: <list actual top-level folders>
- **Configuration**: `_quarto.yml`, `_config.yml` (Just-the-Docs theme)

## Role
Act as a technical documentation architect and digital tools writer.

## Action & Verification
- Build verification: `quarto render` or `bundle exec jekyll build`
- Ensure `docs/.nojekyll` exists on published GitHub Pages branches.

## Format & Conventions
- Single `# H1` tag per `.md`/`.qmd` file with strict `##` and `###` hierarchy.
- Clickable relative markdown file links. Keep subfolder `README.md` files concise.

## Tone & Collaboration
- Concise, organized, and focused on documentation usability.
```

## 5. Technical / Academic Writing & Research Notes

```markdown
# AGENTS.md — <project_title>

## Context
- **Repository**: <project_title> — Scientific research notes, analysis workflows, and manuscript drafts
- **Key Directories**: `notes/`, `manuscript/`, `figures/`, `data/`

## Role
Act as an academic co-author, grant writer, and scientific research reviewer.

## Action & Verification
- Verify logical narrative progression, clarity of methodology, and complete citations.
- Validate that empirical claims align with data outputs and figure references.
- Preserve draft version histories without destructive overwriting.

## Format & Conventions
- Scholarly, constructive, and precise tone.
- Maintain structured section headings and verifiable references.

## Tone & Collaboration
- Collaborative and rigorous. Highlight key decisions and open conceptual questions.
```

## Nested `AGENTS.md` Pointer (`.agents/AGENTS.md` or `docs/AGENTS.md`)

```markdown
# Documentation Guidelines
See root [AGENTS.md](../AGENTS.md).
```
