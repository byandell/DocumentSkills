# Just-the-Docs & Markdown Consolidation Templates

Distilled YAML and Markdown patterns for `refactor-docs`.

## 1. `_config.yml` Default Layout Block (Standalone Jekyll 4 / GitHub Actions)

Standalone Jekyll 4 builds do **not** auto-apply `jekyll-default-layout`. Include an explicit `defaults:` block so pages render with the theme chrome:

```yaml
remote_theme: just-the-docs/just-the-docs

defaults:
  - scope:
      path: ""
    values:
      layout: default
```

## 2. Three-Level Navigation Frontmatter

Just-the-Docs supports at most **3 levels** (`Top` → `Parent` → `Child`). `parent:` and `grand_parent:` must match the exact `title:` strings of their ancestors.

### Level 1 — Top-Level Section (`<section>/README.md`)
```yaml
---
title: "Section Title"
nav_order: 2
has_children: true
---
```

### Level 2 — Subsection (`<section>/<subtopic>/README.md`)
```yaml
---
title: "Subtopic Title"
parent: "Section Title"
nav_order: 1
has_children: true
---
```

### Level 3 — Leaf Guide (`<section>/<subtopic>/guide.md`)
```yaml
---
title: "Leaf Guide Title"
parent: "Subtopic Title"
grand_parent: "Section Title"
nav_order: 1
---
```

## 3. Retired Stub Redirect Notice (Non-Breaking Consolidation)

When consolidating a micro-stub into a canonical guide and keeping the old URL alive:

```markdown
---
title: "Old Topic"
nav_exclude: true
---

# Old Topic

This page has moved to [Canonical Guide](canonical_guide.md#old-topic).
```

## 4. Concise Subfolder `README.md` Pattern

```markdown
---
title: "Section Title"
nav_order: 2
has_children: true
---

# Section Title

One-paragraph overview of what lives in this folder.

- [Guide A](guide_a.md) — Short description.
- [Guide B](guide_b.md) — Short description.
```

## 5. Heading & Link Hygiene Checklist

- Exactly one `# H1` title per `.md` file; structure subsections strictly under `##` and `###`.
- Add a concise `## Contents` TOC (with `#anchor` links) for guides exceeding ~150 lines.
- Before deleting any retired stub completely, back-trace all inbound relative and absolute links across the repo.
