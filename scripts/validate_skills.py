#!/usr/bin/env python3
"""
Autonomy, Portability, and Structural Validator for DocumentSkills.

Verifies that every skill in skills/<name>/ is self-contained, portable for
external developers, free of cross-repo coupling, within bloat budgets, and
backed by valid JSON manifests, presets, and Python scripts.
"""

from __future__ import annotations

import json
import py_compile
import re
import sys
from pathlib import Path

MAX_SKILL_LINES = 60
MAX_REF_LINES = 150
MANIFEST_PATHS = [
    Path(".antigravity-plugin/plugin.json"),
    Path(".claude-plugin/plugin.json"),
    Path(".cursor-plugin/plugin.json"),
]
FORBIDDEN_PATTERNS = [
    (re.compile(r"\.\./DocumentTools"), "relative '../DocumentTools' reference"),
    (re.compile(r"/Users/[A-Za-z0-9._-]+"), "hardcoded macOS '/Users/...' path"),
]


def strip_code_fences(text: str) -> str:
    """Remove fenced code blocks before scanning Markdown headings."""
    return re.sub(r"^```.*?^```", "", text, flags=re.DOTALL | re.MULTILINE)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Parse minimal YAML frontmatter (name, description) using stdlib only."""
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, flags=re.DOTALL)
    if not match:
        return {}, text
    fm_block = match.group(1)
    body = text[match.end() :]
    data: dict[str, str] = {}
    name_m = re.search(r"^name:\s*['\"]?([^\s'\"]+)['\"]?\s*$", fm_block, re.MULTILINE)
    if name_m:
        data["name"] = name_m.group(1)
    desc_m = re.search(r"^description:\s*(.+)", fm_block, re.MULTILINE)
    if desc_m:
        data["description"] = desc_m.group(1).strip()
    return data, body


def validate_skill(skill_dir: Path) -> list[str]:
    """Validate one skills/<name>/ directory."""
    errors: list[str] = []
    skill_name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"

    if not skill_md.exists():
        return [f"{skill_dir}: missing SKILL.md"]

    raw = skill_md.read_text(encoding="utf-8")
    lines = raw.splitlines()
    if len(lines) > MAX_SKILL_LINES:
        errors.append(
            f"{skill_md}: {len(lines)} lines exceeds bloat budget ({MAX_SKILL_LINES})"
        )

    fm, body = parse_frontmatter(raw)
    if fm.get("name") != skill_name:
        errors.append(
            f"{skill_md}: frontmatter 'name' ({fm.get('name')!r}) != folder name ({skill_name!r})"
        )
    if not fm.get("description"):
        errors.append(f"{skill_md}: missing frontmatter 'description'")

    no_code = strip_code_fences(body)
    h1_matches = re.findall(r"^#\s+.+$", no_code, flags=re.MULTILINE)
    if len(h1_matches) != 1:
        errors.append(f"{skill_md}: expected 1 '# H1' heading, found {len(h1_matches)}")

    if "## Execution Scope" not in no_code:
        errors.append(f"{skill_md}: missing '## Execution Scope' section")

    footer_marker = "## Further Reading (Human Reference — Do Not Fetch)"
    if footer_marker not in no_code:
        errors.append(f"{skill_md}: missing '{footer_marker}' footer")
    else:
        before_footer, _ = body.split(footer_marker, 1)
        if "byandell.github.io/DocumentTools" in before_footer:
            errors.append(
                f"{skill_md}: DocumentTools URL appears above Further Reading footer"
            )

    # Check bundled relative paths referenced in SKILL.md actually exist
    asset_refs = set(
        re.findall(r"`(?:<skill-dir>/)?((?:references|scripts|assets)/[A-Za-z0-9._/-]+)`", raw)
    )
    for rel_ref in sorted(asset_refs):
        if rel_ref.endswith("/"):
            continue
        if not (skill_dir / rel_ref).exists():
            errors.append(f"{skill_md}: referenced asset '{rel_ref}' does not exist")
    if asset_refs and "<skill-dir>" not in raw:
        errors.append(f"{skill_md}: references bundled files but omits '<skill-dir>' resolution")

    # Validate references/ bloat budget
    refs_dir = skill_dir / "references"
    if refs_dir.exists():
        for ref_file in sorted(refs_dir.rglob("*")):
            if ref_file.is_file():
                ref_lines = len(ref_file.read_text(encoding="utf-8").splitlines())
                if ref_lines > MAX_REF_LINES:
                    errors.append(
                        f"{ref_file}: {ref_lines} lines exceeds reference budget ({MAX_REF_LINES})"
                    )

    # Check forbidden patterns across all text files in the skill directory
    for file_path in sorted(skill_dir.rglob("*")):
        if not file_path.is_file() or "__pycache__" in file_path.parts:
            continue
        try:
            content = file_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pattern, label in FORBIDDEN_PATTERNS:
            if pattern.search(content):
                errors.append(f"{file_path}: contains forbidden {label}")
        if file_path.suffix in {".py", ".R"} and "DocumentTools" in content:
            errors.append(f"{file_path}: {file_path.suffix} script hardcodes 'DocumentTools'")

    return errors


def validate_repo(root: Path) -> list[str]:
    """Run all repository-level checks."""
    errors: list[str] = []
    skills_root = root / "skills"
    if not skills_root.is_dir():
        return ["Missing top-level skills/ directory"]

    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir())
    skill_names = {p.name for p in skill_dirs}

    for skill_dir in skill_dirs:
        errors.extend(validate_skill(skill_dir))

    # Validate JSON plugin manifests
    for rel_manifest in MANIFEST_PATHS:
        manifest_path = root / rel_manifest
        if not manifest_path.exists():
            errors.append(f"Missing plugin manifest: {rel_manifest}")
            continue
        try:
            json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel_manifest}: invalid JSON ({exc})")

    # Validate presets/*.json
    presets_dir = root / "presets"
    if presets_dir.is_dir():
        for preset_file in sorted(presets_dir.glob("*.json")):
            raw = preset_file.read_text(encoding="utf-8")
            for pattern, label in FORBIDDEN_PATTERNS:
                if pattern.search(raw):
                    errors.append(f"{preset_file}: contains forbidden {label}")
            try:
                data = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"{preset_file}: invalid JSON ({exc})")
                continue
            for entry in data.get("entries", []):
                for included in entry.get("include_only", []):
                    if included not in skill_names:
                        errors.append(
                            f"{preset_file}: unknown skill '{included}' in include_only"
                        )

    # Syntax-check all Python scripts
    py_files = sorted(skills_root.rglob("*.py")) + sorted((root / "scripts").glob("*.py"))
    for py_file in py_files:
        if "__pycache__" in py_file.parts:
            continue
        try:
            py_compile.compile(str(py_file), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"{py_file}: syntax error ({exc})")

    return errors


def main() -> int:
    """CLI entry point."""
    root = Path(__file__).resolve().parent.parent
    errors = validate_repo(root)
    if errors:
        print(f"FAIL: {len(errors)} validation error(s) found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    skill_count = sum(1 for p in (root / "skills").iterdir() if p.is_dir())
    print(f"PASS: {skill_count} skills, manifests, presets, and Python scripts validated cleanly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
