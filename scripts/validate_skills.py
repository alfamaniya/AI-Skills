#!/usr/bin/env python3
"""Read-only validation of Agent Skill directories."""
from __future__ import annotations
import argparse
import re
from pathlib import Path
from typing import Iterable
from urllib.parse import unquote, urlsplit
import yaml

NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^)\s]+)(?:\s+[^)]*)?\)")
FENCE_PATTERN = re.compile(r"^\s*((?:\x60){3,}|~{3,})")


def strip_fenced_code(markdown: str) -> str:
    output: list[str] = []
    fence_char: str | None = None
    fence_length = 0
    for line in markdown.splitlines():
        match = FENCE_PATTERN.match(line)
        if match:
            marker = match.group(1)
            if fence_char is None:
                fence_char, fence_length = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_length:
                fence_char, fence_length = None, 0
            continue
        if fence_char is None:
            output.append(line)
    return "\n".join(output)


def check_code_fences(markdown: str, path: Path) -> list[str]:
    issues: list[str] = []
    fence_char: str | None = None
    fence_length = 0
    opening_line = 0
    for line_number, line in enumerate(markdown.splitlines(), start=1):
        match = FENCE_PATTERN.match(line)
        if not match:
            continue
        marker = match.group(1)
        if fence_char is None:
            fence_char, fence_length = marker[0], len(marker)
            opening_line = line_number
        elif marker[0] == fence_char and len(marker) >= fence_length:
            fence_char, fence_length, opening_line = None, 0, 0
    if fence_char is not None:
        issues.append(f"{path}: unclosed code fence opened at line {opening_line}")
    return issues


def read_frontmatter(skill_file: Path) -> tuple[dict | None, list[str]]:
    try:
        lines = skill_file.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        return None, [f"{skill_file}: cannot read file: {exc}"]
    if not lines or lines[0].strip() != "---":
        return None, [f"{skill_file}: YAML frontmatter must start on line 1"]
    closing_index = next(
        (i for i in range(1, len(lines)) if lines[i].strip() == "---"), None
    )
    if closing_index is None:
        return None, [f"{skill_file}: YAML frontmatter has no closing '---'"]
    try:
        metadata = yaml.safe_load("\n".join(lines[1:closing_index]))
    except yaml.YAMLError as exc:
        return None, [f"{skill_file}: invalid YAML frontmatter: {exc}"]
    if not isinstance(metadata, dict):
        return None, [f"{skill_file}: frontmatter must contain a YAML mapping"]
    return metadata, []


def check_metadata(skill_file: Path, metadata: dict) -> list[str]:
    issues: list[str] = []
    folder_name = skill_file.parent.name
    name = metadata.get("name")
    description = metadata.get("description")
    if not isinstance(name, str) or not name.strip():
        issues.append(f"{skill_file}: 'name' must be a non-empty string")
    else:
        if len(name) > 64:
            issues.append(f"{skill_file}: 'name' exceeds 64 characters")
        if not NAME_PATTERN.fullmatch(name):
            issues.append(f"{skill_file}: 'name' must use lowercase letters, digits, and single hyphens")
        if name != folder_name:
            issues.append(f"{skill_file}: name '{name}' does not match folder '{folder_name}'")
    if not isinstance(description, str) or not description.strip():
        issues.append(f"{skill_file}: 'description' must be a non-empty string")
    elif len(description) > 1024:
        issues.append(f"{skill_file}: 'description' exceeds 1024 characters")
    return issues


def check_local_links(skill_file: Path, markdown: str) -> list[str]:
    issues: list[str] = []
    for match in LINK_PATTERN.finditer(strip_fenced_code(markdown)):
        target = match.group(1).strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1]
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or target.startswith("/") or not parsed.path:
            continue
        local_target = (skill_file.parent / unquote(parsed.path)).resolve()
        if not local_target.exists():
            issues.append(f"{skill_file}: linked local path does not exist: {parsed.path}")
    return issues


def validate_skill(skill_file: Path) -> list[str]:
    metadata, issues = read_frontmatter(skill_file)
    try:
        markdown = skill_file.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        return issues + [f"{skill_file}: cannot read Markdown: {exc}"]
    issues.extend(check_code_fences(markdown, skill_file))
    if metadata is not None:
        issues.extend(check_metadata(skill_file, metadata))
    issues.extend(check_local_links(skill_file, markdown))
    return issues


def validate_skills(skills_dir: Path) -> list[str]:
    if not skills_dir.is_dir():
        return [f"Skills directory does not exist: {skills_dir}"]
    skill_files = sorted(skills_dir.rglob("SKILL.md"))
    if not skill_files:
        return [f"No SKILL.md files found under: {skills_dir}"]
    return [issue for skill_file in skill_files for issue in validate_skill(skill_file)]


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only validation of Agent Skills.")
    parser.add_argument("--skills-dir", type=Path, default=Path(".agents/skills"),
                        help="Directory containing skill folders (default: .agents/skills)")
    args = parser.parse_args(argv)
    issues = validate_skills(args.skills_dir)
    if issues:
        print(f"Validation failed: {len(issues)} issue(s) found.")
        for issue in issues:
            print(f"- {issue}")
        return 1
    print(f"Validation passed: all skills under '{args.skills_dir}' are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
