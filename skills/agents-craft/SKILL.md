---
name: agents-craft
description: >-
  Scaffold or refine a token-efficient project AGENTS.md file using the CRAFT
  framework (Context, Role, Action & Verification, Format, Tone) matched to the
  repository archetype. Use when the user asks to create or update AGENTS.md.
---

# Scaffold Project `AGENTS.md` (CRAFT Framework)

## Execution Scope

- **Self-contained**: Use only this `SKILL.md`, `references/templates.md`, and files inside the active repository. Resolve `<skill-dir>` as the directory containing this `SKILL.md`; do **not** inspect sibling repositories, search outside the workspace, fetch external URLs, or run `git log`.

## Steps

1. **Inspect the Active Repository (Fast Top-Level Scan)**:
   - List top-level files/folders and read only key metadata files present (`README.md`, `DESCRIPTION`, `pyproject.toml`, `package.json`, `_config.yml`, `_quarto.yml`, existing `AGENTS.md`).
   - Identify the repo archetype: (1) Pure R package / Shiny app, (2) Pure Python / geospatial, (3) Dual R + Python polyglot, (4) Documentation / Quarto / Jekyll site, or (5) Technical / academic writing.
   - Note real directories, config files, and exact local verification commands (`devtools::check()`, `pytest`, `quarto render`, etc.).
2. **Draft a Concise `AGENTS.md` (20–35 Lines)**:
   - Read `references/templates.md` in this skill directory for the matching CRAFT template and adapt it strictly to files and commands that actually exist in the repository.
   - Because `AGENTS.md` loads on every turn, keep it tight, imperative, and organized into the 5 **CRAFT** sections: **Context**, **Role**, **Action & Verification**, **Format & Conventions**, **Tone & Collaboration**.
3. **Check Cascading Rules**:
   - Do not duplicate universal rules already present in any user-level global instructions file (e.g., `~/.agents/AGENTS.md`) if already known—do not search outside the workspace.
   - If the repo uses `.agents/AGENTS.md` or `docs/AGENTS.md` alongside root `AGENTS.md`, use the 2-line pointer pattern from `references/templates.md`.
   - If the repo is a Just-the-Docs Jekyll site, include `nav_exclude: true` in YAML frontmatter.

## Verification

- Confirm `AGENTS.md` has a single `# H1` heading, stays concise (~20–35 lines), and references only real paths and commands present in the active repository.

## Further Reading (Human Reference — Do Not Fetch)

- [AI Agents](https://byandell.github.io/DocumentTools/AI/context/agents/) and [CRAFT Templates](https://byandell.github.io/DocumentTools/AI/prompts/agents_craft_templates/)
