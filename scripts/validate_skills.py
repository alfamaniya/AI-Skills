#!/usr/bin/env python3
"""Read-only validation and advisory quality checks for Agent Skill directories."""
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
HEADING_PATTERN = re.compile(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
PLACEHOLDER_PATTERN = re.compile(
    r"\b(TODO|TBD|FIXME|lorem ipsum|to be determined|insert (?:text|content|example) here)\b",
    re.IGNORECASE,
)
VAGUE_INSTRUCTION_PATTERN = re.compile(
    r"\b(handle\b.{0,40}\bappropriately|as appropriate|as needed|when necessary|etc\.)\b",
    re.IGNORECASE,
)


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


def extract_sections(markdown: str) -> list[tuple[int, str, str]]:
    """Extract every heading section, ending at the next same-or-higher heading."""
    lines = strip_fenced_code(markdown).splitlines()
    heading_rows: list[tuple[int, int, str]] = []
    for index, line in enumerate(lines):
        match = HEADING_PATTERN.match(line)
        if match:
            heading_rows.append((index, len(match.group(1)), match.group(2).strip()))

    sections: list[tuple[int, str, str]] = []
    for position, (line_index, level, heading) in enumerate(heading_rows):
        end_index = len(lines)
        for next_index, next_level, _ in heading_rows[position + 1:]:
            if next_level <= level:
                end_index = next_index
                break
        content = "\n".join(lines[line_index + 1:end_index]).strip()
        sections.append((level, heading, content))
    return sections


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


def check_quality_advisories(skill_file: Path, markdown: str) -> list[str]:
    """Return conservative, heuristic content-review suggestions; never fail validation."""
    visible_markdown = strip_fenced_code(markdown)
    sections = extract_sections(markdown)
    headings = [heading.lower() for _, heading, _ in sections]
    heading_text = " ".join(headings)
    body_text = visible_markdown.lower()
    checks = [
        (
            re.search(r"\b(purpose|goal|objective)\b", heading_text)
            and re.search(r"\b(scope|when to use|triggers?)\b", heading_text),
            "purpose and activation scope",
        ),
        (
            (re.search(r"\b(inputs?|prerequisites?)\b", heading_text) or re.search(r"\b(inputs?|prerequisites?)\b", body_text))
            and (re.search(r"\b(outputs?|deliverables?)\b", heading_text) or re.search(r"\b(outputs?|deliverables?)\b", body_text)),
            "inputs and expected outputs",
        ),
        (re.search(r"\b(workflow|procedure|steps?)\b", heading_text), "an actionable workflow"),
        (
            re.search(r"\b(non-goals?|boundaries|safety|limitations|edge cases?)\b", heading_text)
            or re.search(r"\b(incomplete|ambiguous|conflicting|unavailable|error handling)\b", body_text),
            "boundaries and edge-case handling",
        ),
        (
            re.search(r"\b(examples?|tests?|acceptance|verification)\b", heading_text),
            "an example, test, or verification guidance",
        ),
    ]
    suggestions = [
        f"{skill_file}: quality review suggestion — consider making {label} more explicit."
        for present, label in checks if not present
    ]

    for _, heading, content in sections:
        if not content and _ >= 2:
            suggestions.append(
                f"{skill_file}: quality review suggestion — section '{heading}' has no content."
            )

    if PLACEHOLDER_PATTERN.search(visible_markdown):
        suggestions.append(
            f"{skill_file}: quality review suggestion — replace placeholder or TODO text with completed instructions."
        )

    unquoted_text = re.sub(r'"[^"\n]*"', "", visible_markdown)
    if VAGUE_INSTRUCTION_PATTERN.search(unquoted_text):
        suggestions.append(
            f"{skill_file}: quality review suggestion — clarify vague directives with observable actions or decision rules."
        )

    workflow_sections = [
        content for _, heading, content in sections
        if re.search(r"\b(workflow|procedure|steps?)\b", heading, re.IGNORECASE)
    ]
    if workflow_sections and not any(
        re.search(r"^\s*(?:#{1,6}\s*)?(?:\d+[.)]\s+|[-*+]\s+)\S", content, re.MULTILINE)
        for content in workflow_sections
    ):
        suggestions.append(
            f"{skill_file}: quality review suggestion — express the workflow as ordered steps or clearly sequenced actions."
        )

    return suggestions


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


def review_skill_quality(skills_dir: Path) -> list[str]:
    """Collect advisory-only quality suggestions for every discovered skill."""
    if not skills_dir.is_dir():
        return []
    suggestions: list[str] = []
    for skill_file in sorted(skills_dir.rglob("SKILL.md")):
        try:
            markdown = skill_file.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            continue  # The structural validator reports the read error.
        suggestions.extend(check_quality_advisories(skill_file, markdown))
    return suggestions


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Read-only validation and advisory review of Agent Skills.")
    parser.add_argument("--skills-dir", type=Path, default=Path(".agents/skills"),
                        help="Directory containing skill folders (default: .agents/skills)")
    args = parser.parse_args(argv)
    issues = validate_skills(args.skills_dir)
    suggestions = review_skill_quality(args.skills_dir)
    if issues:
        print(f"Validation failed: {len(issues)} issue(s) found.")
        for issue in issues:
            print(f"- {issue}")
    else:
        print(f"Validation passed: all skills under '{args.skills_dir}' are structurally valid.")
    if suggestions:
        print(f"\nQuality review suggestions (advisory only; do not fail validation): {len(suggestions)}")
        for suggestion in suggestions:
            print(f"- {suggestion}")
    else:
        print("\nNo quality-review suggestions detected by the heuristic checks.")
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
