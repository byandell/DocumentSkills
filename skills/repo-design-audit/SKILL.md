---
name: repo-design-audit
description: >-
  Audit a repository's architecture archetype, folder layout, deployment and
  public/private boundary gates, and AI/.agents metadata fit, and produce a
  concise design audit document. Use when the user asks to evaluate or document
  repo design, archetype, build-output boundaries, or sovereignty gates—not AI
  rules (use agents-craft) or module-level code guides (use devel-guide).
---

# Repository Design Audit

## Execution Scope

- **Self-contained**: Resolve `<skill-dir>` as the directory containing this `SKILL.md`. Read `<skill-dir>/references/archetypes-checklist.md` and inspect the **active workspace repository** by default.
- Do **not** scan parent directories (`..`) or sibling repos unless the user explicitly names a target path in their prompt. Do not fetch external URLs.

## Steps

1. **Inspect Top-Level Structure & Configs**:
   - Check top-level directories, `.gitignore`, build/package manifests (`DESCRIPTION`, `pyproject.toml`, `package.json`, `Cargo.toml`, `_config.yml`, `_quarto.yml`), `.github/workflows/`, and agent metadata (`AGENTS.md`, `CLAUDE.md`, `.agents/`, `llms.txt`).
   - Read `<skill-dir>/references/archetypes-checklist.md` to match the repository against the 6 archetypes and boundary patterns.
2. **Assess Architecture & Boundaries**:
   - Classify the **Archetype** (Simple, Language Package/App, Documentation, Hybrid, Monorepo, or Metarepo) and note whether graduation to another archetype is warranted.
   - Audit **Deployment & Build-Output Hygiene**: verify build artifacts (`_site/`, `dist/`, `site_libs/`, raw data) are cleanly separated from source or gitignored, and check `.nojekyll` if deploying static sites.
   - Audit **Sovereignty & Leak Gates** (when applicable): root `.gitignore` allowlists, isolated publish roots (`site/` or `docs/`), pre-push/CI leak or schema gates, or read-only CI for local-only tools.
   - Audit **AI / `.agents` Integration**: check whether `AGENTS.md`, `CLAUDE.md`, or `.agents/skills.json` match the repo's scope without leaking local-only configs.
3. **Write or Update the Audit Output**:
   - Write the concise audit to the user-requested path (default `DESIGN.md` or inline report if no file was requested) without duplicating existing `deploy.md`, `access.md`, or `sovereign.md` docs.
   - Include: Archetype summary, annotated folder layout, boundary/deployment findings, AI/agent fit, and concrete next-step recommendations.

## Verification

- Confirm every reported file path, workflow, and `.gitignore` rule was empirically observed in the inspected repository, and that any written Markdown file has a single `# H1` and valid relative links.

## Further Reading (Human Reference — Do Not Fetch)

- [Design a Repo](https://byandell.github.io/DocumentTools/github/design/) and [Design a Metarepo](https://byandell.github.io/DocumentTools/github/design/metarepo/)
