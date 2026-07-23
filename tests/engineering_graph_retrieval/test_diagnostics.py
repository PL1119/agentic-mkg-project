import tempfile
import unittest
from pathlib import Path

from src.engineering_graph_retrieval.retrieval import run_phase3b1_evaluation_suite

from tests.engineering_graph_retrieval.helpers import sha256_tree


class DiagnosticsTests(unittest.TestCase):
    def test_real_and_synthetic_outputs_separated(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            summary = run_phase3b1_evaluation_suite(output_root=root)
            self.assertEqual(0, summary["real_mode"]["active_accepted_equation_count"])
            self.assertGreaterEqual(summary["synthetic_mode"]["active_accepted_equation_count"], 1)
            self.assertTrue((root / "diagnostics" / "real_mode_summary.json").exists())
            self.assertTrue((root / "diagnostics" / "synthetic_mode_summary.json").exists())

    def test_prior_phase_outputs_remain_unchanged(self):
        protected_roots = [
            Path("outputs/engineering_knowledge_builder_prototype"),
            Path("outputs/engineering_knowledge_verifier_prototype"),
            Path("outputs/engineering_knowledge_controller_prototype"),
            Path("outputs/engineering_knowledge_graph"),
        ]
        before = {str(root): sha256_tree(root) for root in protected_roots}
        with tempfile.TemporaryDirectory() as tmpdir:
            _ = run_phase3b1_evaluation_suite(output_root=Path(tmpdir))
        after = {str(root): sha256_tree(root) for root in protected_roots}
        self.assertEqual(before, after)
