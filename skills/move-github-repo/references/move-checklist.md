# GitHub Repo Move & Rename Reference

## 1. Pre-Move Config & CI/CD Checklist

- **Jekyll (`_config.yml`)**: Update `url: "https://<new_owner_lower>.github.io"`, `baseurl: "/<new_repo>"`, `title`, and `nav_external_links`.
- **R packages (`DESCRIPTION`, `_pkgdown.yml`)**: Update `URL` and `BugReports` in `DESCRIPTION`, and `url:` in `_pkgdown.yml`.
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

## 3. Post-Move Local Remote Update (Prefer SSH)

**Prefer SSH** for `origin`—especially after moving to a GitHub Organization, where HTTPS pushes commonly fail with `403` due to Org OAuth restrictions or owner-scoped fine-grained PATs:

```bash
git remote set-url origin git@github.com:<new_owner>/<new_repo>.git
git remote -v
```

*(Optionally verify SSH authentication first with `ssh -T git@github.com`.)*

### Optional HTTPS Fallback & Org OAuth Approval

Only if SSH is unavailable, use HTTPS (`git remote set-url origin https://github.com/<new_owner>/<new_repo>.git`). If pushing over HTTPS to a GitHub Organization via an IDE (VS Code, Positron, RStudio, Git Credential Manager) fails with `403` / OAuth permission errors:

1. **Personal GitHub Settings (fastest for org owners)**: Profile avatar → **Settings → Applications → Authorized OAuth Apps** → select your IDE/Git app → under **Organization access**, click **Grant** next to `<new_owner>`.
2. **Organization Settings**: Open `https://github.com/organizations/<new_owner>/settings/oauth_application_policy` (**Settings → Third-party Access → OAuth application policy**) → approve pending apps or click **Remove restrictions**.

## 4. Legacy GitHub Pages Redirect (Option A vs. Option B)

GitHub Pages does **not** auto-redirect old `https://<old_owner_lower>.github.io/<old_repo>/` URLs after a rename or owner transfer. Choose the option matching your transfer scope:

| Option | Best For | Preserves `github.com/<old_owner>/<old_repo>` Git/Code Redirect? |
| :--- | :--- | :--- |
| **Option A: Redirect Stub Repo** (`<old_owner>/<old_repo>`) | Repo renames or transfers **outside** your GitHub domain (e.g., `byandell/MafADiscovery` → `Chalab2022/MafADiscovery`) | **No** — creating a new repo at `<old_owner>/<old_repo>` overrides GitHub's native redirect (add a `README.md` pointing to the new repo) |
| **Option B: User/Org Root Site** (`<old_owner>/<old_owner>.github.io`) | Transfers to an organization **still managed by you** when you already host `<old_owner>.github.io` (e.g., `byandell/ewing` → `byandell-syseth/ewing`) | **Yes** — do **not** create `<old_owner>/<old_repo>`; GitHub keeps `git clone` / `pak::pak()` redirects working |

### Option A: Redirect Stub Repository (`<old_owner>/<old_repo>`)

Create a public repo named `<old_repo>` under `<old_owner>` with GitHub Pages enabled (`main` / `/ (root)`) containing `index.html`, `404.html`, and a `README.md` pointing to `https://github.com/<new_owner>/<new_repo>`:

#### `index.html`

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

#### `404.html` (Preserves Deep Links)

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

### Option B: User/Org Root Site Redirect (`<old_owner>/<old_owner>.github.io`)

Do **not** create `<old_owner>/<old_repo>`. Instead, in `<old_owner>/<old_owner>.github.io`:

1. Add `<old_repo>/index.html` with the same `index.html` content as Option A (handles `https://<old_owner_lower>.github.io/<old_repo>/`).
2. Add a path-guarded redirect block to root `404.md` (Jekyll) or `404.html` (handles deep links like `/<old_repo>/articles/...` or `/<old_repo>/demos/` without affecting other 404s):

```html
<script>
  if (window.location.pathname === "/<old_repo>" || window.location.pathname.startsWith("/<old_repo>/")) {
    const path = window.location.pathname.slice("/<old_repo>".length);
    window.location.replace("https://<new_owner_lower>.github.io/<new_repo>" + (path || "/") + window.location.search + window.location.hash);
  }
</script>
```

## 5. Optional: Rename Legacy Default Branch (`master` → `main`)

When migrating an older repository whose default branch is still `master`:

1. **Rename on GitHub** (Web UI **Settings → Branches** → rename icon next to `master`, or via `gh` CLI; `gh api` prints the JSON branch object on success):

```bash
gh api -X POST repos/<new_owner>/<new_repo>/branches/master/rename -f new_name=main
```

2. **Sync local clone**:

```bash
git branch -m master main
git fetch origin
git branch -u origin/main main
git remote set-head origin -a
```

3. **Check hardcoded references**: Scan `.github/workflows/*.yml`, `config.R`, and raw/blob links in `README.md` for `master` and update to `main` if needed.
