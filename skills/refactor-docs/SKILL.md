---
name: refactor-docs
description: >-
  Refactor and consolidate Markdown and Just-the-Docs documentation sites:
  merge micro-stubs, standardize 3-level Jekyll frontmatter and nav_order,
  add concise folder READMEs and TOCs, and validate links. Use when the user
  asks to reorganize, condense, or clean up documentation navigation.
---

# Refactor Markdown & Just-the-Docs Documentation

## Execution Scope

- **Self-contained**: Use only this `SKILL.md`, `references/just-the-docs.md`, and files inside the active repository (optionally using the `check-links` skill if installed; otherwise audit relative links directly). Resolve `<skill-dir>` as the directory containing this `SKILL.md`; do **not** search parent directories, inspect sibling repositories, or fetch the companion guide URLs below.

## Steps (Phased — Report Out Between Phases)

1. **Phase 1 — Content Consolidation**:
   - Identify fragmented micro-stubs (10–30 line notes) and group them into canonical topic guides.
   - Preserve all unique links, code blocks, and commentary under structured `##` and `###` headings (single `# H1` per file).
   - Either replace retired stubs with a 3-line redirect notice (`nav_exclude: true`) or—if removing stubs completely—first back-trace and update all inbound links across the repo.
2. **Phase 2 — Frontmatter, Hierarchy & TOCs**:
   - Read `references/just-the-docs.md` for exact `_config.yml` `defaults:`, 3-level frontmatter, and redirect stub templates.
   - Verify `_config.yml` includes a `defaults:` block setting `layout: default` for pages (required for standalone Jekyll 4 / GitHub Actions builds, which do not auto-apply `jekyll-default-layout`).
   - Enforce Just-the-Docs' 3-level hierarchy (`Site` → `parent` → `grand_parent` + `parent`), ensuring every parent page has `has_children: true` and sequential `nav_order`.
   - Verify exact spelling of `parent:` and `grand_parent:` titles (mismatches break breadcrumbs).
   - Keep subfolder `README.md` pages concise and high-level with direct relative links, and add/update a Table of Contents for long guides.
3. **Phase 3 — Validation**:
   - Audit internal relative paths and anchor links across modified files.
   - Verify site/slide builds (`quarto render` or `bundle exec jekyll build` if available) and run the `check-links` skill (`check_links.py`) for external links if installed.

## Verification

- Confirm every modified `.md` file has exactly one `# H1` title, valid frontmatter, and zero broken relative links.

## Further Reading (Human Reference — Do Not Fetch)

- [Refactor Docs](https://byandell.github.io/DocumentTools/AI/prompts/refactor/) and [Just-the-Docs](https://byandell.github.io/DocumentTools/AI/prompts/justthedocs/)
