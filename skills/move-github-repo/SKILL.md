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
   - Update `_config.yml` (`url`, `baseurl`, `nav_external_links`), `config.R` (`owner`, `repo`—remove hardcoded fallback blocks), `DESCRIPTION` (`URL`, `BugReports`), `_pkgdown.yml` (`url`), `_quarto.yml`, `.Rproj` filename, and `.github/workflows/*.yml` (replace hardcoded owner/repo with `${{ github.repository_owner }}` / `${{ github.event.repository.name }}` and include `config.R`/`_config.yml` in `on.push.paths:` if filtered).
   - Update governance and link references across `*.md`, `*.qmd`, `*.R`, `*.py`, `*.yml` (case-insensitive for mixed-case GitHub Pages subdomains `tolower(owner).github.io`).
3. **Rebuild Tracked Static Outputs**:
   - If `docs/*.html` or rendered slides are tracked in Git, recompile them (`quarto render`, `Rscript render_docs.R`, etc.) so navbars and links reflect the new identity.
4. **Prepare Post-Move Actions for the User**:
   - Provide exact commands to update local `git remote set-url origin git@github.com:<new_owner>/<new_repo>.git` (**prefer SSH**, especially for GitHub Organizations where HTTPS often fails with 403 / OAuth restrictions). Include HTTPS + **Org OAuth approval steps** (Personal **Settings → Applications → Authorized OAuth Apps → Grant**, or Org **Settings → Third-party Access → OAuth application policy**) only as a fallback when SSH is unavailable.
   - Address **Deployed GitHub Pages Redirect** (GitHub Pages does not auto-redirect old `*.github.io/<old_repo>` URLs after a rename or owner transfer):
     - **Option A — Redirect Stub Repository (`<old_owner>/<old_repo>`)**: Use when renaming a repo or transferring outside your own GitHub domain (e.g., `byandell/MafADiscovery` → `Chalab2022/MafADiscovery`). Tradeoff: creating a new stub repo disables GitHub's native code/git redirect on `github.com/<old_owner>/<old_repo>`.
     - **Option B — User/Org Root Site Redirect (`<old_owner>/<old_owner>.github.io`)**: Use when moving to an organization you still manage (e.g., `byandell/ewing` → `byandell-syseth/ewing`). Add `<old_repo>/index.html` and a path-guarded `/<old_repo>` branch in root `404.md`/`404.html`—forwards Pages root + deep links while preserving GitHub's native code/git redirect.
   - If `.git/config` or remote refs still use a legacy `master` default branch, provide the optional `master` → `main` rename and local sync commands from `references/move-checklist.md` and check workflows/configs for hardcoded `master` references.
   - Include collaborator pre-invite reminder (preserves issue assignees in org moves) and optional inbound link back-tracing (via `check-links` if installed).

## Verification

- Run the scoped stale-reference `grep` gate from `<skill-dir>/references/move-checklist.md` and confirm **zero** unintended matches for the old `(owner, repo)` pair while preserving links to unrelated repos.

## Further Reading (Human Reference — Do Not Fetch)

- [Move a Repo](https://byandell.github.io/DocumentTools/github/move/) and [Links, Sync & Redirect Stubs](https://byandell.github.io/DocumentTools/github/move/links_redirects/)
