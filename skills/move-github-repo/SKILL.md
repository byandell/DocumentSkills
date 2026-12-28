---
name: move-github-repo
description: >-
  Run a pre- and post-migration audit when renaming a GitHub repository,
  transferring ownership to another user/org, or moving personal work to a
  GitHub Organization. Use when the user asks to rename, transfer, or migrate
  a GitHub repo while preserving GitHub Pages URLs, CI/CD, and links.
---

# Move or Rename a GitHub Repository

## Execution Scope

- **Self-contained**: Resolve `<skill-dir>` as the directory containing this `SKILL.md`. Operate strictly on `<skill-dir>/references/move-checklist.md` and files inside the active repository.
- Do **not** inspect sibling repositories or run `git commit` / `git push` automatically; leave git commits, pushes, and GitHub Web UI actions to the user.

## Steps

1. **Identify Migration Scenario & Parameters**:
   - Confirm scenario (**A: Rename** `owner/old -> owner/new`, **B: Transfer** `old_owner/repo -> new_owner/repo`, or **C: Move personal work to Org**) and exact `old_owner`, `new_owner`, `old_repo`, `new_repo`.
   - Read `<skill-dir>/references/move-checklist.md` for single-source-of-truth configs, sync patterns, and redirect stub templates.
2. **Audit & Update Single-Source-of-Truth Configs**:
   - Update `_config.yml` (`url`, `baseurl`, `nav_external_links`), `config.R` (`owner`, `repo`—remove hardcoded fallback blocks), `_quarto.yml`, `.Rproj` filename, and `.github/workflows/*.yml` (replace hardcoded owner/repo with `${{ github.repository_owner }}` / `${{ github.event.repository.name }}` and include `config.R`/`_config.yml` in `on.push.paths:` if filtered).
   - Update governance and link references across `*.md`, `*.qmd`, `*.R`, `*.py`, `*.yml` (case-insensitive for mixed-case GitHub Pages subdomains `tolower(owner).github.io`).
3. **Rebuild Tracked Static Outputs**:
   - If `docs/*.html` or rendered slides are tracked in Git, recompile them (`quarto render`, `Rscript render_docs.R`, etc.) so navbars and links reflect the new identity.
4. **Prepare Post-Move Actions for the User**:
   - Provide exact commands to update local `git remote set-url origin ...`, optional legacy **Redirect Stub Repository** files (`index.html` + `404.html` for GitHub Pages 404 prevention), collaborator pre-invite reminder (preserves issue assignees in org moves), and optional inbound link back-tracing (via `check-links` if installed).

## Verification

- Run the scoped stale-reference `grep` gate from `<skill-dir>/references/move-checklist.md` and confirm **zero** unintended matches for the old `(owner, repo)` pair while preserving links to unrelated repos.

## Further Reading (Human Reference — Do Not Fetch)

- [Move a Repo](https://byandell.github.io/DocumentTools/github/move/) and [Links, Sync & Redirect Stubs](https://byandell.github.io/DocumentTools/github/move/links_redirects/)
