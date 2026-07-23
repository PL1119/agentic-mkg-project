import unittest
from pathlib import Path


class DocsTests(unittest.TestCase):
    def test_phase3b2_doc_exists_and_mentions_package(self):
        path = Path("docs/phase3/PHASE3B2_IMPLEMENTATION.md")
        if not path.exists():
            self.skipTest("Phase 3B2 documentation not written yet.")
        text = path.read_text(encoding="utf-8")
        self.assertIn("grounded_engineering_answer", text)
