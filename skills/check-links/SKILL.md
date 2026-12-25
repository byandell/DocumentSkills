---
name: check-links
description: >-
  Audit external HTTP/HTTPS URLs, internal relative Markdown links, and inbound
  cross-repo references before moving or removing documentation files. Use when
  the user asks to check broken links, audit URLs, or back-trace inbound links.
---

# Check Links & Audit Broken References

## Execution Scope

- **Self-contained**: Use only this `SKILL.md`, its bundled `scripts/` (`scripts/check_links.py`, `scripts/check_inbound_links.py`, `scripts/add_glyphs.py`), and files in the active repository. Resolve `<skill-dir>` as the directory containing this `SKILL.md`; do **not** search parent directories, inspect sibling repositories (unless the user explicitly asks to back-trace inbound links and provides `--scan-dir`), or fetch the companion guide URL below.

## Steps

1. **External URL Audit**:
   - Run `python3 <skill-dir>/scripts/check_links.py` from the target repository root (or `--file <path>` for a single document).
   - Optional flags: `--ignore-ssl`, `--threads 30`, `--timeout 5`, `--wayback-year <YYYY>`, `--report <path>`.
   - Inspect `link_check_report.md` (gitignored) for status codes `>= 400`, timeouts, or SSL errors.
2. **Categorize & Resolve Broken URLs**:
   - **Slug/structure change (404)**: Search the root domain for the moved page and update the URL.
   - **Bot-blocked / paywalled but valid**: Verify in a browser or mark with `⚠️` rather than deleting.
   - **Permanently dead**: Replace with a Wayback Machine snapshot (`--wayback-year`) or remove after confirming with the user.
   - **Never hallucinate replacement URLs**; only use empirically verified URLs.
3. **Internal Relative Link Audit**:
   - Verify all relative `.md`, `.html`, and `#anchor` links resolve to existing files and headings.
4. **Back-Trace Inbound Links Before Moving or Removing Files (Opt-In)**:
   - Within the active repo, search with `grep -rn "<filename>" .`.
   - Only when the user explicitly requests cross-repo inbound checking, run `python3 <skill-dir>/scripts/check_inbound_links.py --scan-dir <parent-dir> [--base-url <url>]` (auto-detects `--base-url` from `_config.yml` when present).

## Verification

- Re-run `python3 <skill-dir>/scripts/check_links.py --file <edited-file>` (or full scan) and confirm resolved links return HTTP `< 400` or exit code `0`.

## Further Reading (Human Reference — Do Not Fetch)

- [Check Links](https://byandell.github.io/DocumentTools/AI/prompts/check_links/)
