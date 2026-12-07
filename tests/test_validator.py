"""Unit tests for scripts/validate_skills.py."""
from pathlib import Path
import tempfile
import unittest
from scripts.validate_skills import validate_skills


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


if __name__ == "__main__":
    unittest.main()
