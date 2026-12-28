---
name: devel-guide
description: >-
  Create or update a contributor-facing DEVELOPER.md architecture guide (and
  optional package vignettes or docs/devel/ sub-guides) for an R package,
  Python project, documentation site, or hybrid R/Python repository. Use when
  the user asks to document codebase architecture, module boundaries, data
  flow, or developer onboarding—not AI agent rules (use agents-craft) or
  repository archetype/boundary audits (use repo-design-audit).
---

# Create Developer Architecture Guides

## Execution Scope

- **Self-contained**: Resolve `<skill-dir>` as the directory containing this `SKILL.md`. Use only this `SKILL.md`, `<skill-dir>/references/archetypes.md`, and files inside the active repository.
- Do **not** inspect sibling repositories, scan `..`, probe `~/.agents/`, or fetch external URLs.

## Steps

1. **Detect Repository Archetype & Entrypoints**:
   - Inspect top-level structure (`DESCRIPTION`, `R/`, `vignettes/`, `pyproject.toml`, `src/`, `_config.yml`, `_quarto.yml`, `README.md`, `AGENTS.md`).
   - Classify as **R Package**, **Python Project**, **Documentation Site**, or **Hybrid R/Python** and read `<skill-dir>/references/archetypes.md` for the matching layout and section template.
2. **Map Real Architecture & Boundaries**:
   - Inventory source modules by functional category (data loading, modeling, UI/Shiny modules, CLI entrypoints, build scripts).
   - Trace inputs/outputs, reactive or pipeline data flow, configuration files, and environment/testing commands actually present in the repository.
3. **Draft Complementary Developer Docs (Zero Duplication)**:
   - Write root `DEVELOPER.md` (and ecosystem sub-guides where appropriate: `vignettes/DeveloperGuide.Rmd` for R, `docs/devel/python.md` for Python/hybrid) with a single `# H1` title, structured `##` sections, and a concise Mermaid flow diagram if modules interact.
   - Keep `DEVELOPER.md` focused on contributor architecture and extension patterns—link to `README.md` (user overview) and `AGENTS.md` (AI rules) instead of duplicating them.
4. **Wire Navigation & Links**:
   - Use valid relative Markdown links to real files and register new vignettes or guides in `_pkgdown.yml` or `_quarto.yml` if those configs exist.

## Verification

- Confirm every referenced file path, module name, and test/build command exists in the repository.
- Verify single `# H1`, clean relative links, and run the project's local doc build (`quarto render`, `devtools::build_vignettes()`, or `pytest`) if configured.

## Further Reading (Human Reference — Do Not Fetch)

- [Create Developer Guides](https://byandell.github.io/DocumentTools/AI/prompts/devel_guide/)
