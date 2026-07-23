import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_promotion.constants import REVIEW_ONLY_MODE
from src.engineering_knowledge_promotion.graph_promotion import run_real_promotion_workflow


class RealPilotTests(unittest.TestCase):
    def test_real_review_only_run_generates_packets_without_promotion(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            result = run_real_promotion_workflow(
                mode=REVIEW_ONLY_MODE,
                output_root=Path(temp_dir) / "promotion",
                graph_output_root=Path(temp_dir) / "graph",
            )

            self.assertEqual(result["proposals_audited"], 12)
            self.assertEqual(result["review_packets_generated"], 12)
            self.assertEqual(result["explicit_decisions_loaded"], 0)
            self.assertIsNone(result["graph_version_created"])
