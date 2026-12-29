---
name: video-outline
description: >-
  Capture structured, timestamped Markdown outlines from YouTube videos or
  webinar series using yt-dlp, jq, and normalized WebVTT captions, with
  optional Just-the-Docs embedded YouTube player timestamp seeking. Use when
  the user asks to outline YouTube videos, normalize .vtt captions, or wire
  in-place video timestamps.
---

# Capture YouTube Video Outlines

## Execution Scope

- **Self-contained**: Resolve `<skill-dir>` as the directory containing this `SKILL.md`. Use only this `SKILL.md`, `<skill-dir>/references/outline-template.md`, `<skill-dir>/scripts/normalize_vtt.py`, `<skill-dir>/assets/head_custom.html`, and files inside the active repository.
- Do **not** inspect sibling repositories, scan `..`, or invent unverified external URLs for mentioned organizations.

## Steps

1. **Preflight CLI & Policy Check**:
   - Confirm `yt-dlp` and `jq` are installed (`command -v yt-dlp jq`) and confirm output filenames and transcript retention policy with the user.
   - Read `<skill-dir>/references/outline-template.md` for `yt-dlp`/`jq` extraction flags, section order, speaker-link rules, and copyright/`.gitignore` guidance.
2. **Extract Metadata & Normalize Captions**:
   - Fetch `.info.json` and English `.vtt` captions with `yt-dlp --skip-download`, save a compact `metadata.json`, and remove bulky `*.info.json` files.
   - Normalize rolling captions into ~30-second `[HH:MM:SS]` blocks using `python3 <skill-dir>/scripts/normalize_vtt.py <input.vtt> <output.txt>`.
   - Enforce copyright hygiene by default: add `*.vtt` and `*.txt` transcript paths to `.gitignore` and `_config.yml` `exclude:` unless the user explicitly has permission to publish verbatim transcripts.
3. **Draft Structured Markdown Outlines**:
   - Follow the exact top-to-bottom section order in `<skill-dir>/references/outline-template.md` (Executive Summary paragraph under `# H1`, TOC, optional Embedded Video `<iframe>`, Speakers & Panelists with linked bold names, Timestamped Outline, Q&A, Key Themes, Organizations, Glossary, Notable Quotes, Repo Connections, Technical Details).
   - If the user requests in-place timestamp seeking on a Just-the-Docs site, copy `<skill-dir>/assets/head_custom.html` into `_includes/head_custom.html` and add a sorted `speakers:` timeline to YAML frontmatter.

## Verification

- Verify every `&t=<seconds>s` parameter matches its displayed `HH:MM:SS` timestamp and lies within `[0, duration]` from `metadata.json`.
- Confirm single `# H1`, valid relative links, and that raw `.vtt`/`.txt` transcripts are excluded from Git and Jekyll builds.

## Further Reading (Human Reference — Do Not Fetch)

- [Video Outline Capture Workflow](https://byandell.github.io/DocumentTools/guides/video/)
