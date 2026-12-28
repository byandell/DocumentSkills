# GitHub Repo Move & Rename Reference

## 1. Pre-Move Config & CI/CD Checklist

- **Jekyll (`_config.yml`)**: Update `url: "https://<new_owner_lower>.github.io"`, `baseurl: "/<new_repo>"`, `title`, and `nav_external_links`.
- **R / Shiny (`config.R`)**: Centralize `GITHUB_CONFIG <- list(owner = "<new_owner>", repo = "<new_repo>", branch = "main")` and derive lowercase `pages_url`. Remove hardcoded `if (!exists("GITHUB_CONFIG"))` fallback blocks in `app.R` or `render_docs.R`; fail loudly with `stop("Missing config.R")` instead.
- **RStudio project**: Rename `<old_repo>.Rproj` to `<new_repo>.Rproj`.
- **GitHub Actions (`.github/workflows/*.yml`)**:
  - Replace hardcoded owner/repo URLs with `${{ github.repository_owner }}` and `${{ github.event.repository.name }}`.
  - If `on.push.paths:` is used, ensure `config.R` / `_config.yml` are included so identity changes trigger rebuilds.
- **Org transfers**: Invite collaborators to the destination organization **before** transferring, or GitHub clears their issue assignees.

## 2. Mandatory Stale-Reference `grep` Gate

Scope to the exact `(old_owner, old_repo)` pair so legitimate links to *other* repositories owned by `old_owner` are not falsely flagged:

```bash
# macOS / Linux (Rename: old_repo -> new_repo)
grep -rniE "(<owner>\.github\.io/<old_repo>|github\.com/<owner>/<old_repo>)" . --exclude-dir=.git

# macOS / Linux (Owner transfer: old_owner -> new_owner)
grep -rniE "(<old_owner>\.github\.io/<repo>|github\.com/<old_owner>/<repo>|owner\s*=\s*['\"]<old_owner>['\"])" . --exclude-dir=.git
```

```powershell
# Windows (PowerShell)
Select-String -Path (Get-ChildItem -Recurse -File | Where-Object { $_.FullName -notmatch '\\\.git\\' }) `
  -Pattern '(<old_owner>\.github\.io/<old_repo>|github\.com/<old_owner>/<old_repo>)'
```

## 3. Post-Move Local Remote Update

```bash
git remote set-url origin https://github.com/<new_owner>/<new_repo>.git
git remote -v
```

If pushing to a GitHub Organization via IDE fails with OAuth errors, switch to SSH (`git@github.com:<new_owner>/<new_repo>.git`) or approve the OAuth app in org settings.

## 4. Legacy GitHub Pages Redirect Stub Repository

GitHub Pages does **not** auto-redirect old `*.github.io/<old_repo>` URLs after a rename. Create a public repo named `<old_repo>` with GitHub Pages enabled (`main` / `/ (root)`) containing:

### `index.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Redirecting...</title>
  <meta http-equiv="refresh" content="0; url=https://<new_owner_lower>.github.io/<new_repo>/">
  <link rel="canonical" href="https://<new_owner_lower>.github.io/<new_repo>/">
  <script>
    window.location.replace("https://<new_owner_lower>.github.io/<new_repo>/" + window.location.search + window.location.hash);
  </script>
</head>
<body>
  <p>Moved to <a href="https://<new_owner_lower>.github.io/<new_repo>/"><new_repo></a>.</p>
</body>
</html>
```

### `404.html` (Preserves Deep Links)

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Redirecting...</title>
  <script>
    const newBase = "https://<new_owner_lower>.github.io/<new_repo>";
    const oldBase = "/<old_repo>";
    let path = window.location.pathname;
    if (path.startsWith(oldBase)) path = path.slice(oldBase.length);
    window.location.replace(newBase + path + window.location.search + window.location.hash);
  </script>
</head>
<body>
  <p>Redirecting to <a href="https://<new_owner_lower>.github.io/<new_repo>/"><new_repo></a>...</p>
</body>
</html>
```
