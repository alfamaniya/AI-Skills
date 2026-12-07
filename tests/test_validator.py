"""Unit tests for scripts/validate_skills.py."""
from pathlib import Path
import tempfile
import unittest
from scripts.validate_skills import (
    check_quality_advisories,
    review_skill_quality,
    validate_skills,
)


class ValidateSkillsTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.skills_dir = Path(self.temp_dir.name) / "skills"
        self.skills_dir.mkdir()

    def write_skill(self, folder_name="sample-skill", body="# Sample\n"):
        skill_dir = self.skills_dir / folder_name
        skill_dir.mkdir(parents=True, exist_ok=True)
        skill_file = skill_dir / "SKILL.md"
        skill_file.write_text(
            "---\n" + f"name: {folder_name}\n"
            "description: A sample skill for validator tests.\n---\n\n" + body,
            encoding="utf-8",
        )
        return skill_file

    def test_valid_skill_passes(self):
        self.write_skill()
        self.assertEqual(validate_skills(self.skills_dir), [])

    def test_missing_local_reference_is_reported(self):
        self.write_skill(body="[Reference](references/missing.md)\n")
        issues = validate_skills(self.skills_dir)
        self.assertTrue(any("linked local path does not exist" in x for x in issues))

    def test_unclosed_code_fence_is_reported(self):
        fence = chr(96) * 3
        self.write_skill(body=fence + "python\nprint('hello')\n")
        issues = validate_skills(self.skills_dir)
        self.assertTrue(any("unclosed code fence" in x for x in issues))

    def test_invalid_yaml_is_reported(self):
        skill_dir = self.skills_dir / "sample-skill"
        skill_dir.mkdir()
        (skill_dir / "SKILL.md").write_text(
            "---\nname: [invalid\n---\n# Sample\n", encoding="utf-8"
        )
        issues = validate_skills(self.skills_dir)
        self.assertTrue(any("invalid YAML frontmatter" in x for x in issues))

    def test_name_must_match_folder(self):
        skill_file = self.write_skill()
        skill_file.write_text(
            "---\nname: another-name\ndescription: A sample skill for validator tests.\n---\n",
            encoding="utf-8",
        )
        issues = validate_skills(self.skills_dir)
        self.assertTrue(any("does not match folder" in x for x in issues))

    def test_no_skills_is_reported(self):
        issues = validate_skills(self.skills_dir)
        self.assertTrue(any("No SKILL.md files found" in x for x in issues))

    def test_quality_advisories_flag_missing_sections(self):
        skill_file = self.write_skill(body="# A title\n")
        suggestions = check_quality_advisories(skill_file, skill_file.read_text(encoding="utf-8"))
        self.assertEqual(len(suggestions), 5)
        self.assertTrue(all("quality review suggestion" in item for item in suggestions))

    def test_complete_skill_has_no_structural_quality_advisories(self):
        skill_file = self.write_skill(body="""# Sample Skill
## Purpose
A clear purpose.
## When to use
Use for this task.
## Inputs and prerequisites
Provide source material.
## Workflow
1. Inspect input.
2. Produce the result.
## Output
Return a structured result.
## Safety and boundaries
Handle missing and ambiguous information.
## Example
A representative example.
""")
        suggestions = check_quality_advisories(skill_file, skill_file.read_text(encoding="utf-8"))
        self.assertEqual(suggestions, [])

    def test_quality_suggestions_do_not_fail_structural_validation(self):
        self.write_skill(body="# Title only\n")
        self.assertEqual(validate_skills(self.skills_dir), [])
        self.assertEqual(len(review_skill_quality(self.skills_dir)), 5)


if __name__ == "__main__":
    unittest.main()
