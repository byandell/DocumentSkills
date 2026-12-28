# Video Outline Capture Reference

## 1. Extract Metadata & Captions (`yt-dlp` + `jq`)

```bash
yt-dlp --write-info-json --write-sub --write-auto-sub \
  --sub-lang en --sub-format vtt --skip-download \
  -P video/transcripts -o '%(id)s.%(ext)s' '<YOUTUBE_URL>'

jq '{id, title, upload_date, duration, duration_string, channel, chapters,
     subtitles_keys: (.subtitles | keys),
     auto_keys: (.automatic_captions | keys | map(select(startswith("en")))),
     description}' video/transcripts/*.info.json
```

Save durable fields to `video/transcripts/metadata.json` and delete bulky `*.info.json` files (avoid committing expiring CDN URLs).

## 2. Top-to-Bottom Outline Section Order

1. **Metadata header**: Video link, channel, upload date, duration, caption source, series navigation.
2. **Table of Contents**: Anchor links to all `##` sections (placed above Executive Summary).
3. **Executive Summary**: 1 concise paragraph.
4. **Embedded Video** *(optional, Just-the-Docs)*:
   ```html
   <iframe id="yt-player"
     src="https://www.youtube.com/embed/<VIDEO_ID>?enablejsapi=1"
     title="<Video Title>" width="100%" height="450"
     style="aspect-ratio: 16 / 9; height: auto;" frameborder="0"
     allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
     allowfullscreen></iframe>
   ```
5. **Speakers & Panelists**: Roles, affiliations, auto-caption spelling notes. In the `Speaker` column, link each bold speaker name to their first timestamp (`[**Name**](https://www.youtube.com/watch?v=<id>&t=<sec>s)`), keeping italic qualifiers like `*(Audience Q&A)*` outside the link.
6. **Timestamped Outline**: Clickable deep links (`https://www.youtube.com/watch?v=<id>&t=<seconds>s`).
7. **Q&A / Interactive Exchanges Breakdown**
8. **Key Themes & Takeaways**
9. **Mentioned Organizations, Programs & Resources** *(with timestamps; never invent unverified URLs)*
10. **Acronyms & Terms Glossary**
11. **Notable Quotes** *(lightly cleaned, with timestamps and speaker attribution)*
12. **Connections to Repository / Project Themes**

## 3. Optional Live Speaker Frontmatter (Pairs with `assets/head_custom.html`)

```yaml
speakers:
  - [18, "Speaker One"]
  - [145, "Speaker Two"]
```

## 4. Copyright & Repository Hygiene Policy

- **Track in Git**: Outlines, series hub `README.md`, and compact `video/transcripts/metadata.json`.
- **Keep local (do not publish verbatim transcripts without permission)**:
  - Add `video/transcripts/*.vtt` and `video/transcripts/*.txt` to `.gitignore`.
  - Add `video/transcripts/` under `exclude:` in `_config.yml`.
