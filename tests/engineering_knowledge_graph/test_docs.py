import unittest
from pathlib import Path


class DocsTests(unittest.TestCase):
    def test_phase3a5_doc_contains_rollback(self):
        path = Path("docs/phase3/PHASE3A5_IMPLEMENTATION.md")
        self.assertTrue(path.exists())
        text = path.read_text(encoding="utf-8")
        self.assertIn("## Rollback", text)
        self.assertIn("src/engineering_knowledge_graph/", text)
        self.assertIn("outputs/engineering_knowledge_graph/", text)


if __name__ == "__main__":
    unittest.main()
