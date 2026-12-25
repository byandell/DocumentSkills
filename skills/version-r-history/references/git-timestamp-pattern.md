# Git Timestamp Reconstruction Pattern

Distilled command reference for `version-r-history`. Always present the discovered version sets, ordering, and timestamps to the user and obtain explicit approval before running `git commit`.

## 1. Discover Versioned Sets

Match `<basename>[ _]v[0-9]+.R` and group by `<basename>` (ignore singleton sets with only one version):

```bash
# macOS / Linux: list candidate versioned R files with ISO-8601 mtime
find . -maxdepth 3 -type f -regextype posix-extended \
  -regex '.*/.+[ _]v[0-9]+\.R$' 2>/dev/null | sort
```

*(On macOS BSD `find`, use `find -E . -maxdepth 3 -type f -regex '.*/.+[ _]v[0-9]+\.R$' | sort`.)*

## 2. Read Original File Timestamp (ISO-8601)

```bash
# macOS (BSD stat — modification time)
stat -f "%Sm" -t "%Y-%m-%dT%H:%M:%S%z" "path/to/analysis_v1.R"

# Linux (GNU stat — modification time)
stat -c "%y" "path/to/analysis_v1.R"
```

```powershell
# Windows PowerShell
(Get-Item "path\to\analysis_v1.R").LastWriteTime.ToString("yyyy-MM-ddTHH:mm:sszzz")
```

## 3. Reconstruct Linear Commits (`v1` → `vN`)

Never delete or overwrite any `*_vN.R` original. Copy each version onto `<basename>.R` in ascending numeric order (`1, 2, ..., 10` — numeric sort, not lexicographic):

```bash
# Example for one version step (after user approval):
cp "analysis_v1.R" "analysis.R"
git add "analysis.R"
GIT_AUTHOR_DATE="2024-03-15T14:22:00-0500" \
GIT_COMMITTER_DATE="2024-03-15T14:22:00-0500" \
  git commit -m "v1"
```

```powershell
# Windows PowerShell equivalent
Copy-Item "analysis_v1.R" "analysis.R"
git add "analysis.R"
$env:GIT_AUTHOR_DATE = "2024-03-15T14:22:00-05:00"
$env:GIT_COMMITTER_DATE = "2024-03-15T14:22:00-05:00"
git commit -m "v1"
Remove-Item Env:GIT_AUTHOR_DATE, Env:GIT_COMMITTER_DATE
```

## 4. Verification Command

```bash
git log --format="%h %ad %s" --date=iso -- "analysis.R"
git status --short
```

Confirm:
- Commits appear in `v1 → vN` order with each version's original date.
- All `*_v*.R` files remain intact and untouched.
- Never run `git push`.
