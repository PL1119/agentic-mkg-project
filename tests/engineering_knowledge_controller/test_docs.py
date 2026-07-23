import unittest
from pathlib import Path


class ControllerDocsTests(unittest.TestCase):
    def test_phase3a4_doc_contains_rollback_instructions(self):
        path = Path("docs/phase3/PHASE3A4_IMPLEMENTATION.md")
        self.assertTrue(path.exists())
        text = path.read_text(encoding="utf-8")
        self.assertIn("## Rollback", text)
        self.assertIn("src/engineering_knowledge_controller/", text)
        self.assertIn("outputs/engineering_knowledge_controller_prototype/", text)


if __name__ == "__main__":
    unittest.main()
