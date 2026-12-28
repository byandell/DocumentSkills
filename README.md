# DocumentSkills

Standalone, lightweight collection of reusable [Agent Skills](https://agentskills.io/home) (`SKILL.md` runbooks) spun off from [DocumentTools](https://byandell.github.io/DocumentTools). Each skill is self-contained—including its canonical helper scripts and styling assets—so you can clone this repository (`< 1 MB`) and attach it to any project without pulling down narrative docs or rendered slides.

## Quick Start

### 1. Clone Locally

```bash
# macOS / Linux
git clone https://github.com/byandell/DocumentSkills.git ~/Documents/GitHub/DocumentSkills
```

```powershell
# Windows (PowerShell)
git clone https://github.com/byandell/DocumentSkills.git "$env:USERPROFILE\Documents\GitHub\DocumentSkills"
```

### 2. Attach Globally (`skills.json`)

Point `~/.agents/skills.json` (`%USERPROFILE%\.agents\skills.json` on Windows, symlinked to `~/.gemini/config/skills.json` for Antigravity) to the `skills/` directory:

```json
{
  "entries": [
    {
      "path": "/Users/<user-name>/Documents/GitHub/DocumentSkills/skills"
    }
  ]
}
```

*(On Windows, use `"C:/Users/<user-name>/Documents/GitHub/DocumentSkills/skills"`.)*

### 3. Selective Adoption (`presets/`) or Plugin Install

- **Selective presets**: Copy or `inherits` a bundle from [`presets/`](presets/)—[`core.json`](presets/core.json), [`docs.json`](presets/docs.json), or [`r-dev.json`](presets/r-dev.json)—or add `"include_only": [...]` in your `skills.json`.
- **Plugin manifests**: Ships `.antigravity-plugin/plugin.json`, `.claude-plugin/plugin.json`, and `.cursor-plugin/plugin.json` for one-toggle plugin installation, while remaining directly discoverable via standard `skills/<name>/SKILL.md` in Codex, Gemini CLI, Cursor, and GitHub Copilot.
- **Single-skill copy**: Copy any individual `skills/<name>/` folder directly into a project's `.agents/skills/` directory.

---

## Skills Catalog (Wave 1)

| Skill | Purpose | Bundled Assets | Companion Guide (`DocumentTools`) |
| :--- | :--- | :--- | :--- |
| [`agents-craft`](skills/agents-craft/SKILL.md) | Scaffold or refine a concise project `AGENTS.md` (CRAFT framework) | `references/templates.md` | [AI Agents](https://byandell.github.io/DocumentTools/AI/context/agents/), [CRAFT Templates](https://byandell.github.io/DocumentTools/AI/prompts/agents_craft_templates/) |
| [`check-links`](skills/check-links/SKILL.md) | Audit external URLs, internal Markdown links, and inbound cross-repo references | `scripts/check_links.py`, `scripts/check_inbound_links.py`, `scripts/add_glyphs.py` | [Check Links](https://byandell.github.io/DocumentTools/AI/prompts/check_links/) |
| [`quarto-slides`](skills/quarto-slides/SKILL.md) | Create, style, render, and export Quarto RevealJS or `.pptx` slide decks | `assets/custom.scss`, `references/deck-template.qmd` | [Quarto Slides](https://byandell.github.io/DocumentTools/AI/prompts/quarto/) |
| [`refactor-docs`](skills/refactor-docs/SKILL.md) | Consolidate Markdown & Just-the-Docs sites, 3-level frontmatter, and TOCs | `references/just-the-docs.md` | [Refactor Docs](https://byandell.github.io/DocumentTools/AI/prompts/refactor/), [Just-the-Docs](https://byandell.github.io/DocumentTools/AI/prompts/justthedocs/) |
| [`r-workflow-package`](skills/r-workflow-package/SKILL.md) | Modularize a monolithic R script into an R package with `roxygen2` & S3 methods | `references/templates.md` | [R Workflow Packaging](https://byandell.github.io/DocumentTools/AI/prompts/workflow/) |
| [`version-r-history`](skills/version-r-history/SKILL.md) | Reconstruct linear Git history from legacy versioned `*_vN.R` scripts | `references/git-timestamp-pattern.md` | [Version GitHub Docs](https://byandell.github.io/DocumentTools/AI/prompts/github/) |
| [`volcano-plot`](skills/volcano-plot/SKILL.md) | Build an interactive R volcano plot (`plotly`, `limma`, `bslib`) with FDR `q` / raw `p` toggle | `references/blueprints.md` | [Volcano Plot Guide](https://byandell.github.io/DocumentTools/datasci/volcano/), [R Blueprints](https://byandell.github.io/DocumentTools/R/visualize/volcano/) |

---

## Metarepo & Companion Documentation

- **Narrative guides, slides, and prompt incubator**: [byandell.github.io/DocumentTools](https://byandell.github.io/DocumentTools)
- **Metarepo plan & Wave 2 roadmap**: [DocumentSkills Metarepo Plan](https://byandell.github.io/DocumentTools/AI/skills/documentskills/)
- **License**: [GNU General Public License v3.0](LICENSE)
