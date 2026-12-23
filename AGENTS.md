# AGENTS.md — DocumentSkills Repository

## Context
- **Repository**: Standalone, lightweight Agent Skills repository (`https://github.com/byandell/DocumentSkills`), sister repo to [`DocumentTools`](https://byandell.github.io/DocumentTools).
- **Layout**: Flat one-level `skills/<name>/SKILL.md` (AgentSkills.io standard), multi-agent plugin manifests (`.antigravity-plugin/`, `.claude-plugin/`, `.cursor-plugin/`), and selective `presets/*.json`.

## Role
Act as an Agent Skills architect maintaining portable, self-contained, verifiable skill runbooks.

## Action & Verification
- **Self-contained skills**: Bundle any required helper scripts in `skills/<name>/scripts/` and styling/reference templates in `skills/<name>/assets/` or `references/` so cloning `DocumentSkills` alone is sufficient.
- **No site bloat**: Keep this repository lightweight (`< 1 MB`)—no Jekyll site, Quarto HTML slides, `site_libs/`, or large screenshots.
- **Verify locally before handoff**:
  - Validate JSON manifests & presets (`python3 -m json.tool` or `ruby -rjson`).
  - Syntax-check bundled Python scripts (`python3 -m py_compile skills/*/scripts/*.py`).
  - Confirm every `skills/<name>/SKILL.md` has valid YAML frontmatter (`name` matching folder name, concise `description`), a single `# H1`, and a `Companion guide:` link to `https://byandell.github.io/DocumentTools/...`.
- **No automatic `git commit` or `git push`**: Leave staging, committing, and pushing to the user.

## Format & Conventions
- Keep `skills/` strictly one level deep for automatic discovery across Antigravity, Claude Code, Codex, Cursor, Gemini CLI, and GitHub Copilot.
- Pair macOS/Linux commands with Windows PowerShell equivalents in `README.md`.
- Keep `README.md` concise (~80–120 lines); put deep conceptual narratives and teaching slides in `DocumentTools`.

## Tone & Collaboration
- Concise, imperative, and direct. Provide complete drop-in edits.
