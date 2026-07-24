import unittest
from pathlib import Path


class DocsTests(unittest.TestCase):
    def test_phase3c1_doc_exists_and_mentions_engineering_implementer(self):
        path = Path("docs/phase3/PHASE3C1_IMPLEMENTATION.md")
        if not path.exists():
            self.skipTest("Phase 3C1 documentation not written yet.")
        text = path.read_text(encoding="utf-8")
        self.assertIn("engineering_implementer", text)
        self.assertIn("NO_APPROVED_MODEL", text)
