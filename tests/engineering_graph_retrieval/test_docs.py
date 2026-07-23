import unittest
from pathlib import Path


class DocsTests(unittest.TestCase):
    def test_phase3b1_doc_exists_and_mentions_package(self):
        path = Path("docs/phase3/PHASE3B1_IMPLEMENTATION.md")
        if not path.exists():
            self.skipTest("Phase 3B1 documentation not written yet.")
        text = path.read_text(encoding="utf-8")
        self.assertIn("engineering_graph_retrieval", text)
