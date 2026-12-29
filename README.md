# DocumentSkills

Standalone, lightweight collection of reusable [Agent Skills](https://agentskills.io/home) (`SKILL.md` runbooks) spun off from [DocumentTools](https://byandell.github.io/DocumentTools). Each skill is self-contained—including its canonical helper scripts, distilled references, and styling assets—so you can clone this repository (`< 1 MB`) and attach it to any project without pulling down narrative docs or rendered slides.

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

- **Selective presets**: Copy or `inherits` a domain bundle from [`presets/`](presets/)—[`core.json`](presets/core.json) (everyday essentials), [`docs.json`](presets/docs.json) (Documentation & Publishing), [`repo.json`](presets/repo.json) (AI & Repository Architecture), or [`r-dev.json`](presets/r-dev.json) (R, Shiny & Data Science)—or add `"include_only": [...]` in your `skills.json`.
- **Plugin manifests**: Ships `.antigravity-plugin/plugin.json`, `.claude-plugin/plugin.json`, and `.cursor-plugin/plugin.json` for one-toggle plugin installation, while remaining directly discoverable via standard `skills/<name>/SKILL.md` in Codex, Gemini CLI, Cursor, and GitHub Copilot.
- **Single-skill copy**: Copy any individual `skills/<name>/` folder directly into a project's `.agents/skills/` directory.

---

## Skills Catalog

| Skill | Preset | Purpose | Bundled Assets | Companion Guide (`DocumentTools`) |
| :--- | :--- | :--- | :--- | :--- |
| [`check-links`](skills/check-links/SKILL.md) | `docs`, `core` | Audit external URLs, internal Markdown links, and inbound cross-repo references | `scripts/check_links.py`, `scripts/check_inbound_links.py`, `scripts/add_glyphs.py` | [Check Links](https://byandell.github.io/DocumentTools/AI/prompts/check_links/) |
| [`quarto-slides`](skills/quarto-slides/SKILL.md) | `docs` | Create, style, render, and export Quarto RevealJS (including PDF-to-slides distillation) or `.pptx` decks | `assets/custom.scss`, `references/deck-template.qmd`, `references/pdf-to-slides.md` | [Quarto Slides](https://byandell.github.io/DocumentTools/AI/prompts/quarto/) |
| [`refactor-docs`](skills/refactor-docs/SKILL.md) | `docs`, `core` | Consolidate Markdown & Just-the-Docs sites, 3-level frontmatter, and TOCs | `references/just-the-docs.md` | [Refactor Docs](https://byandell.github.io/DocumentTools/AI/prompts/refactor/), [Just-the-Docs](https://byandell.github.io/DocumentTools/AI/prompts/justthedocs/) |
| [`render-rmd-pages`](skills/render-rmd-pages/SKILL.md) | `docs` | Pre-render `.Rmd` tutorials into self-contained Jekyll `.md` pages with base64 plots | `scripts/render_rmd.R`, `references/frontmatter-pattern.md` | [Render Rmd](https://byandell.github.io/DocumentTools/AI/prompts/render_rmd/) |
| [`video-outline`](skills/video-outline/SKILL.md) | `docs` | Capture timestamped YouTube outlines (`yt-dlp`, `jq`, normalized VTT) & optional in-place player seek | `scripts/normalize_vtt.py`, `assets/head_custom.html`, `references/outline-template.md` | [Video Outlines](https://byandell.github.io/DocumentTools/guides/video/) |
| [`agents-craft`](skills/agents-craft/SKILL.md) | `repo`, `core` | Scaffold or refine a concise project `AGENTS.md` (CRAFT framework) | `references/templates.md` | [AI Agents](https://byandell.github.io/DocumentTools/AI/context/agents/), [CRAFT Templates](https://byandell.github.io/DocumentTools/AI/prompts/agents_craft_templates/) |
| [`devel-guide`](skills/devel-guide/SKILL.md) | `repo` | Create contributor-facing `DEVELOPER.md` architecture guides & vignettes | `references/archetypes.md` | [Develop Guides](https://byandell.github.io/DocumentTools/AI/prompts/devel_guide/) |
| [`move-github-repo`](skills/move-github-repo/SKILL.md) | `repo` | Pre-/post-migration audit for renaming, transferring, or org-moving a GitHub repo | `references/move-checklist.md` | [Move a Repo](https://byandell.github.io/DocumentTools/github/move/) |
| [`repo-design-audit`](skills/repo-design-audit/SKILL.md) | `repo` | Audit repo archetype, build-output boundaries, sovereignty gates, and `.agents` fit | `references/archetypes-checklist.md` | [Design a Repo](https://byandell.github.io/DocumentTools/github/design/) |
| [`nested-design`](skills/nested-design/SKILL.md) | `r-dev` | Analyze nested/repeated-measures GRCBD data (`nlme::lme` REML, BH FDR, BLUP SuperPlots) | `references/grcbd-models.md` | [Nested Designs](https://byandell.github.io/DocumentTools/datasci/nested/) |
| [`r-workflow-package`](skills/r-workflow-package/SKILL.md) | `r-dev` | Modularize a monolithic R script into an R package with `roxygen2` & S3 methods | `references/templates.md` | [R Workflow Packaging](https://byandell.github.io/DocumentTools/AI/prompts/workflow/) |
| [`shiny-gallery`](skills/shiny-gallery/SKILL.md) | `r-dev` | Build Quarto/Shinylive interactive Shiny galleries with optional Plotly debouncer & safe iframes | `references/shinylive-deploy.md`, `references/debouncer.md` | [Shiny Gallery](https://byandell.github.io/DocumentTools/AI/prompts/gallery/), [Debouncer](https://byandell.github.io/DocumentTools/AI/prompts/debouncer/) |
| [`version-r-history`](skills/version-r-history/SKILL.md) | `r-dev` | Reconstruct linear Git history from legacy versioned `*_vN.R` scripts | `references/git-timestamp-pattern.md` | [Version GitHub Docs](https://byandell.github.io/DocumentTools/AI/prompts/github/) |
| [`volcano-plot`](skills/volcano-plot/SKILL.md) | `r-dev` | Build an interactive R volcano plot (`plotly`, `limma`, `bslib`) with FDR `q` / raw `p` toggle | `references/blueprints.md` | [Volcano Plot Guide](https://byandell.github.io/DocumentTools/datasci/volcano/), [R Blueprints](https://byandell.github.io/DocumentTools/R/visualize/volcano/) |

---

## Metarepo & Companion Documentation

- **Narrative guides, slides, and prompt incubator**: [byandell.github.io/DocumentTools](https://byandell.github.io/DocumentTools)
- **Metarepo plan & autonomy workflow**: [DocumentSkills Metarepo Plan](https://byandell.github.io/DocumentTools/AI/skills/documentskills/) · [Skills Autonomy & Portability](https://byandell.github.io/DocumentTools/AI/skills/autonomy/)
- **License**: [GNU General Public License v3.0](LICENSE)
