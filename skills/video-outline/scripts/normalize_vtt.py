#!/usr/bin/env python3
"""Normalize rolling YouTube WebVTT (.vtt) captions into ~30s [HH:MM:SS] blocks."""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

TIME_RE = re.compile(r"^(\d{2}:\d{2}:\d{2})\.\d+\s+-->\s+(\d{2}:\d{2}:\d{2})\.\d+")
TAG_RE = re.compile(r"<[^>]+>")


def to_seconds(hms: str) -> int:
    h, m, s = (int(p) for p in hms.split(":"))
    return h * 3600 + m * 60 + s


def fmt_hms(sec: int) -> str:
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def normalize_vtt(vtt_path: Path, block_seconds: int = 30) -> str:
    """Strip inline VTT tags, deduplicate rolling lines, and group into timed blocks."""
    raw_lines = vtt_path.read_text(encoding="utf-8", errors="replace").splitlines()
    blocks: list[tuple[int, list[str]]] = []
    cur_sec = 0
    last_line = ""

    for line in raw_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
            continue
        tm = TIME_RE.match(stripped)
        if tm:
            cur_sec = to_seconds(tm.group(1))
            continue
        cleaned = html.unescape(TAG_RE.sub("", stripped)).strip()
        cleaned = re.sub(r"\s+", " ", cleaned)
        if not cleaned or cleaned == last_line:
            continue
        if last_line and cleaned.startswith(last_line):
            delta = cleaned[len(last_line) :].strip()
            last_line = cleaned
            if not delta:
                continue
            cleaned = delta
        else:
            last_line = cleaned

        bucket = (cur_sec // block_seconds) * block_seconds
        if not blocks or blocks[-1][0] != bucket:
            blocks.append((bucket, [cleaned]))
        else:
            blocks[-1][1].append(cleaned)

    return "\n\n".join(f"[{fmt_hms(sec)}] {' '.join(parts)}" for sec, parts in blocks) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Normalize rolling WebVTT captions.")
    parser.add_argument("input_vtt", type=Path, help="Input .vtt caption file")
    parser.add_argument("output_txt", type=Path, help="Output normalized .txt file")
    parser.add_argument("--block-seconds", type=int, default=30, help="Grouping interval (default: 30)")
    args = parser.parse_args()

    args.output_txt.parent.mkdir(parents=True, exist_ok=True)
    args.output_txt.write_text(normalize_vtt(args.input_vtt, args.block_seconds), encoding="utf-8")
    print(f"Wrote normalized transcript: {args.output_txt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
