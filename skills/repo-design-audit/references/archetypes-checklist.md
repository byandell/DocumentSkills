# Repository Archetypes & Boundary Audit Checklist

## 1. Six Repository Archetypes

| Archetype | Best For | Key Config Files | Typical Deployment |
| :--- | :--- | :--- | :--- |
| **Simple** | Exploratory scripts, notebooks, notes | `README.md`, `.gitignore` | None or single HTML report |
| **Language Package / App** | Installable R, Python, Node/Vite, or Rust tools | `DESCRIPTION` / `pyproject.toml` / `package.json` / `Cargo.toml` | Registry, `pkgdown`, Vite Pages, or local binary |
| **Documentation** | Guides, slides, prompt/skill hubs | `_config.yml`, `_quarto.yml` | GitHub Pages (Jekyll / Quarto) |
| **Hybrid** | Multi-language apps (R + Python + Shiny + web/edge) | Multiple manifests + CI | GitHub Actions, Posit Connect, or edge proxy |
| **Monorepo** | Tightly coupled projects in one Git history | Workspace config (`package.json`, `nx.json`) | Path-filtered CI/CD pipelines |
| **Metarepo** | Coordinated sibling repos with separate histories | `.code-workspace`, manifest, shared `.agents/` | Coordinated per-repo PRs & CI |

**Graduation signals**:
- Simple → Language Package when helper functions are reused across projects or need tests/versioned installs.
- Documentation → Metarepo when executable skills or tools should spin off into a lightweight sister repo.
- Monorepo → Split repos when clone/packfile size or independent release cycles create friction.

## 2. Deployment & Build-Output Hygiene

- **Ephemeral bundles stay out of `main`**: Ignore `dist/`, `_site/`, `_extensions/`, `.quarto/`, `site_libs/`, `.venv/`, and raw binaries in `.gitignore`; build in GitHub Actions where practical.
- **Static GitHub Pages**: Ensure `.nojekyll` exists in the published root (`docs/`, `site/`, or `_site/`) whenever serving non-Jekyll static assets (Quarto, Vite, Shinylive, `pkgdown`).
- **Vite / SPA portability**: Confirm `base: './'` in `vite.config.*` if the app must run at root, subpath, or inside an iframe, and pin runtime versions (`.nvmrc`, `renv.lock`, `pyproject.toml`).

## 3. Sovereignty, Boundary Gates & Local-Only Patterns

Check for these guardrails whenever a repo handles sensitive, community, or local-only data:

- **Root `.gitignore` allowlist**: Ignore `*` at root and allowlist only publishable paths (`site/`, `.github/`, `README.md`, `LICENSE*`) so local notes and AI configs never enter Git.
- **Automated leak / schema gates**: Pre-push or CI scripts that block verbatim restricted content, enforce file allowlists, or verify zero-network offline execution.
- **Separate publish branches for compiled archives**: Keep `main` restricted to build code and publish checksum-verified (`sha256`) data bundles to `gh-pages`.
- **Local-only native binaries**: Skip web deployment; use read-only CI (`permissions: contents: read`) for build, license, and boundary checks only.

## 4. AI & `.agents` Integration Audit

- **Root `AGENTS.md`**: Concise (20–35 lines), matches archetype, names real build/test commands.
- **Multi-agent hygiene**: Verify local-only overrides (e.g., `.claude/settings.local.json`, local scratch dirs) are gitignored; note `CLAUDE.md` or `llms.txt` if present.
- **Avoid duplicating**: Cross-link existing `deploy.md`, `access.md`, `sovereign.md`, or `DEVELOPER.md` instead of repeating them in `DESIGN.md`.
