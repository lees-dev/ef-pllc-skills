#!/usr/bin/env python3
"""Check every skill against CONVENTIONS.md. Standard library only.

Usage: python3 scripts/validate.py            (from the repository root)
Exit status 1 when any skill breaks a rule; each problem is printed as `<skill>: <problem>`.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugins" / "ef-pllc-skills" / "skills"
NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CHANGELOG = re.compile(r"^> Changelog: \d{4}-\d{2}-\d{2} v\d+\.\d+\.\d+ - .+")
FIELDS = {"name", "description", "metadata", "license", "compatibility", "allowed-tools"}
SECTIONS = ("Before you start", "Steps", "Playbook", "Output", "Verify", "Open items for attorney review")
MTD_RULE = "**Every file you create starts with `MTD-`**"
FILE_NAME_LINE = re.compile(r"(?i)\b(?:file names?(?: of [a-z ]+)?|draft name):|\bfile name `")
UNPREFIXED_DATE = re.compile(r"(?<![\w{-])(?:\{\{)?YY\.MM\.DD")


KEY = re.compile(r"^( *)([A-Za-z0-9_-]+):(?: (.*))?$")


def scalar(raw: str, number: int) -> str:
    """The single-line YAML scalar on frontmatter line `number`; ValueError where a YAML loader would fail."""
    if raw.startswith('"'):
        try:
            value = json.loads(raw)  # a JSON string is a valid YAML double-quoted scalar
        except json.JSONDecodeError as error:
            raise ValueError(f"line {number}: double-quoted value is not closed or escaped correctly ({error.msg})")
        if not isinstance(value, str):
            raise ValueError(f"line {number}: double-quoted value is not a single string")
        return value
    if raw.startswith("'"):
        if len(raw) < 2 or not raw.endswith("'") or "'" in raw[1:-1].replace("''", ""):
            raise ValueError(f"line {number}: single-quoted value is not closed, or has an undoubled '")
        return raw[1:-1].replace("''", "'")
    if raw[:1] in tuple("[]{}&*!|>%@`#,") or raw.startswith(("- ", "? ", ": ")):
        raise ValueError(f"line {number}: unquoted value starts with YAML indicator {raw[:1]!r}; quote it")
    if ": " in raw or " #" in raw or raw.endswith(":"):
        raise ValueError(f"line {number}: unquoted value contains ': ' or ' #', which YAML reads as a key or a comment; quote it")
    return raw


def frontmatter(text: str) -> tuple[dict[str, object], str] | None:
    """The YAML frontmatter (scalars and one level of nested mappings), and the body after it.

    No YAML library ships with Python, so this parses the subset SKILL.md frontmatter uses and
    raises ValueError on any line a YAML loader would reject or read differently.
    """
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        return None
    fields: dict[str, object] = {}
    parent: dict[str, str] | None = None
    child_indent: int | None = None
    for number, line in enumerate(match.group(1).splitlines(), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key_line = KEY.match(line)
        if not key_line:
            raise ValueError(f"line {number} is not `key: value`")
        indent, key, raw = key_line.groups()
        raw = (raw or "").strip()
        if indent:
            if parent is None:
                raise ValueError(f"line {number} is indented under a key that has a value")
            if child_indent is None:
                child_indent = len(indent)
            elif len(indent) != child_indent:
                raise ValueError(f"line {number} is indented {len(indent)} spaces; the keys above it use {child_indent}")
            if key in parent:
                raise ValueError(f"line {number} repeats key {key!r}")
            parent[key] = scalar(raw, number)
            continue
        if key in fields:
            raise ValueError(f"line {number} repeats key {key!r}")
        child_indent = None
        if raw:
            fields[key], parent = scalar(raw, number), None
        else:
            fields[key] = parent = {}
    return fields, match.group(2)


def check(skill: Path) -> list[str]:
    problems = []
    path = skill / "SKILL.md"
    if not path.is_file():
        return ["no SKILL.md"]
    try:
        parsed = frontmatter(path.read_text(encoding="utf-8"))
    except ValueError as error:
        return [f"frontmatter is not valid YAML: {error}"]
    if parsed is None:
        return ["SKILL.md has no frontmatter"]
    fields, body = parsed
    name, description = str(fields.get("name", "")), str(fields.get("description", ""))
    if extra := set(fields) - FIELDS:
        problems.append(f"frontmatter fields claude.ai does not accept: {sorted(extra)}")
    if name != skill.name or not NAME.match(name) or len(name) > 64:
        problems.append("name must equal the folder: lowercase letters, digits, hyphens, at most 64")
    if not name.startswith("ef-"):
        problems.append("name must start with ef-")
    if not description.startswith("Use when"):
        problems.append("description must be a trigger condition starting 'Use when'")
    if len(description) > 200:
        problems.append(f"description is {len(description)} characters; the claude.ai limit is 200")
    lines = [line for line in body.splitlines() if line.strip()]
    if len(lines) < 2 or not lines[0].startswith("# ") or not CHANGELOG.match(lines[1]):
        problems.append("body must open with '# Title' then '> Changelog: YYYY-MM-DD vX.Y.Z - ...'")
    for section in SECTIONS:
        if not re.search(rf"^#+ .*{re.escape(section)}", body, re.M | re.I):
            problems.append(f"missing section: {section}")
    if "DRAFT - FOR ATTORNEY REVIEW" not in body:
        problems.append("missing the draft header label")
    if MTD_RULE not in body:
        problems.append(f"Playbook must carry the line {MTD_RULE} (CONVENTIONS.md)")
    for template in sorted((skill / "templates").glob("*.md")):
        for number, line in enumerate(template.read_text(encoding="utf-8").splitlines(), start=1):
            if FILE_NAME_LINE.search(line) and UNPREFIXED_DATE.search(line):
                problems.append(f"templates/{template.name}:{number}: a draft's file name must start with MTD-")
    if not (skill / "references" / "playbook.md").is_file():
        problems.append("missing references/playbook.md")
    if not any((skill / "templates").glob("*.md")):
        problems.append("missing templates/*.md")
    tests = skill / "tests" / "activation.md"
    if not tests.is_file() or len(re.findall(r"^\d+\. ", tests.read_text(encoding="utf-8"), re.M)) < 3:
        problems.append("tests/activation.md needs at least 3 numbered prompts")
    for linked in re.findall(r"`((?:references|templates)/[^`]+\.md)`", body):
        if not (skill / linked).is_file():
            problems.append(f"SKILL.md names {linked}, which does not exist")
    return problems


def main() -> int:
    skills = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    failures = 0
    for skill in skills:
        for problem in check(skill):
            print(f"{skill.name}: {problem}")
            failures += 1
    print(f"{len(skills)} skills checked, {failures} problems")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
