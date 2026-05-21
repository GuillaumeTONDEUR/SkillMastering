from pathlib import Path
import tempfile
import unittest

from skillmaker.audit import audit_skill
from skillmaker.scaffold import create_skill


class AuditTests(unittest.TestCase):
    def test_scaffold_scores_without_blockers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = create_skill("Test Skill", Path(tmp))
            audit = audit_skill(skill_dir)
            self.assertNotEqual(audit.status, "blocked")
            self.assertGreaterEqual(audit.score, 85)

    def test_missing_description_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "bad-skill"
            skill.mkdir()
            (skill / "SKILL.md").write_text("---\nname: bad-skill\n---\n# Bad\n", encoding="utf-8")
            audit = audit_skill(skill)
            self.assertEqual(audit.status, "blocked")
            self.assertTrue(any(f.code == "missing-description" for f in audit.findings))


if __name__ == "__main__":
    unittest.main()
