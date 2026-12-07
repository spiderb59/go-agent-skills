#!/usr/bin/env python3
"""Stdlib-only validator for go-agent-skills."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATHS = [
    ROOT / "plugin.json",
    ROOT / ".claude-plugin" / "plugin.json",
    ROOT / ".claude-plugin" / "marketplace.json",
    ROOT / ".cursor-plugin" / "plugin.json",
    ROOT / ".cursor-plugin" / "marketplace.json",
]
CURLY_QUOTES = ("\u2018", "\u2019", "\u201c", "\u201d")
MAX_SKILL_LINES = 225


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end = idx
            break
    if end is None:
        return {}, text
    meta: dict[str, str] = {}
    current_key: str | None = None
    for line in lines[1:end]:
        if ":" in line and not line.startswith((" ", "\t")):
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            meta[key] = val
            current_key = key
        elif current_key and line.startswith((" ", "\t")):
            meta[current_key] = (meta[current_key] + " " + line.strip()).strip()
    body = "\n".join(lines[end + 1 :])
    return meta, body


def extract_fenced_blocks(text: str) -> list[tuple[int, str]]:
    blocks: list[tuple[int, str]] = []
    in_block = False
    start_line = 0
    buf: list[str] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith("```"):
            if not in_block:
                in_block = True
                start_line = lineno
                buf = []
            else:
                in_block = False
                blocks.append((start_line, "\n".join(buf)))
        elif in_block:
            buf.append(line)
    return blocks


def check_manifests(errors: list[str]) -> None:
    for path in MANIFEST_PATHS:
        if not path.is_file():
            errors.append(f"Missing manifest: {path.relative_to(ROOT)}")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Malformed JSON in {path.relative_to(ROOT)}: {exc}")
            continue
        if not isinstance(data, dict) or not data.get("name"):
            errors.append(f"Manifest missing 'name': {path.relative_to(ROOT)}")


def check_curly_quotes_in_code(errors: list[str]) -> None:
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        for start_line, block in extract_fenced_blocks(text):
            for q in CURLY_QUOTES:
                if q in block:
                    errors.append(
                        f"Curly quote {q!r} in code block at {md.relative_to(ROOT)}:{start_line}"
                    )


def check_markdown_links(errors: list[str]) -> None:
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts or "aidlc-docs" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        # Strip fenced code blocks so example markdown links aren't checked.
        cleaned_lines: list[str] = []
        in_block = False
        for line in text.splitlines():
            if line.lstrip().startswith("```"):
                in_block = not in_block
                continue
            if not in_block:
                cleaned_lines.append(line)
        cleaned = "\n".join(cleaned_lines)
        for match in link_re.finditer(cleaned):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (md.parent / target_path).resolve()
            if not resolved.exists():
                errors.append(
                    f"Broken relative link in {md.relative_to(ROOT)}: {target}"
                )


def check_rule_ownership(errors: list[str]) -> None:
    ownership_file = ROOT / "docs" / "RULE_OWNERSHIP.md"
    if not ownership_file.is_file():
        return
    text = ownership_file.read_text(encoding="utf-8")
    # Parse markdown table rows: | Rule / Topic | Owner Skill | ...
    seen_rules: dict[str, str] = {}
    for lineno, line in enumerate(text.splitlines(), start=1):
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        rule, owner = cells[0], cells[1]
        if rule in ("Rule", "Rule / Topic", "---", "") or set(rule) <= {"-", ":"}:
            continue
        norm = rule.lower()
        if norm in seen_rules:
            errors.append(
                f"Duplicate rule in RULE_OWNERSHIP.md line {lineno}: {rule!r} "
                f"(already owned by {seen_rules[norm]})"
            )
        else:
            seen_rules[norm] = owner


def check_skills(min_skills: int, skip_twins: bool, errors: list[str]) -> int:
    skills_dir = ROOT / "skills"
    if not skills_dir.is_dir():
        if min_skills > 0:
            errors.append("Missing skills/ directory")
        return 0

    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    if len(skill_dirs) < min_skills:
        errors.append(
            f"Expected at least {min_skills} skills, found {len(skill_dirs)}"
        )

    seen_rule_headings: dict[str, str] = {}
    for sdir in skill_dirs:
        en_file = sdir / "SKILL.md"
        ja_file = sdir / "SKILL.ja.md"
        if not en_file.is_file():
            errors.append(f"Missing SKILL.md in skills/{sdir.name}")
            continue
        if not skip_twins and not ja_file.is_file():
            errors.append(f"Missing SKILL.ja.md in skills/{sdir.name}")

        en_text = en_file.read_text(encoding="utf-8")
        en_lines = en_text.splitlines()
        if len(en_lines) > MAX_SKILL_LINES:
            errors.append(
                f"skills/{sdir.name}/SKILL.md has {len(en_lines)} lines (max {MAX_SKILL_LINES})"
            )

        en_meta, _ = parse_frontmatter(en_text)
        if en_meta.get("name") != sdir.name:
            errors.append(
                f"skills/{sdir.name}/SKILL.md frontmatter name {en_meta.get('name')!r} != {sdir.name!r}"
            )
        if not en_meta.get("description"):
            errors.append(f"skills/{sdir.name}/SKILL.md missing description")

        # Track numbered rule headings (e.g. "### 1. ...") to catch accidental cross-skill duplication
        for line in en_lines:
            m = re.match(r"^###\s+(?:\d+\.\s+)?(.+)$", line.strip())
            if m:
                heading = re.sub(r"\s+", " ", m.group(1).strip().lower())
                if heading in ("checklist", "references", "when to use", "quick reference"):
                    continue
                if heading in seen_rule_headings and seen_rule_headings[heading] != sdir.name:
                    errors.append(
                        f"Duplicate rule heading {m.group(1)!r} in {sdir.name} and {seen_rule_headings[heading]}"
                    )
                else:
                    seen_rule_headings[heading] = sdir.name

        if ja_file.is_file():
            ja_text = ja_file.read_text(encoding="utf-8")
            ja_meta, _ = parse_frontmatter(ja_text)
            if ja_meta.get("name") != sdir.name:
                errors.append(
                    f"skills/{sdir.name}/SKILL.ja.md frontmatter name {ja_meta.get('name')!r} != {sdir.name!r}"
                )
            if not ja_meta.get("description"):
                errors.append(f"skills/{sdir.name}/SKILL.ja.md missing description")
            en_blocks = [b for _, b in extract_fenced_blocks(en_text)]
            ja_blocks = [b for _, b in extract_fenced_blocks(ja_text)]
            if en_blocks != ja_blocks:
                errors.append(
                    f"skills/{sdir.name}/SKILL.ja.md code blocks differ from SKILL.md "
                    f"(EN={len(en_blocks)}, JA={len(ja_blocks)})"
                )

    return len(skill_dirs)


def check_root_twins(skip_twins: bool, errors: list[str]) -> None:
    if skip_twins:
        return
    for en_rel, ja_rel in [
        ("README.md", "README.ja.md"),
        ("docs/decisions.md", "docs/decisions.ja.md"),
    ]:
        if (ROOT / en_rel).is_file() and not (ROOT / ja_rel).is_file():
            errors.append(f"Missing Japanese twin: {ja_rel}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate go-agent-skills repository")
    parser.add_argument("--min-skills", type=int, default=0)
    parser.add_argument(
        "--skip-twins",
        action="store_true",
        help="Skip README.ja.md / decisions.ja.md / SKILL.ja.md checks during early scaffold",
    )
    args = parser.parse_args()

    errors: list[str] = []
    check_manifests(errors)
    check_curly_quotes_in_code(errors)
    check_markdown_links(errors)
    check_rule_ownership(errors)
    count = check_skills(args.min_skills, args.skip_twins, errors)
    check_root_twins(args.skip_twins, errors)

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: validated {count} skills, manifests, code blocks, and links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
