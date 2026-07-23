import tempfile
import unittest
from pathlib import Path

from src.grounded_engineering_answer.answer_builder import run_phase3b2_evaluation_suite

from tests.grounded_engineering_answer.helpers import sha256_tree


class DiagnosticsTests(unittest.TestCase):
    def test_b2_evaluation_suite_separates_real_and_synthetic(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = run_phase3b2_evaluation_suite(output_root=Path(tmpdir))
            self.assertEqual(12, summary["real_mode"]["no_approved_knowledge_responses"])
            self.assertEqual(12, summary["synthetic_mode"]["answers_generated"])

    def test_prior_phase_outputs_remain_unchanged(self):
        protected_roots = [
            Path("outputs/engineering_graph_retrieval"),
            Path("outputs/engineering_knowledge_graph"),
            Path("outputs/engineering_knowledge_controller_prototype"),
            Path("outputs/engineering_knowledge_verifier_prototype"),
            Path("outputs/engineering_knowledge_builder_prototype"),
        ]
        before = {str(root): sha256_tree(root) for root in protected_roots}
        with tempfile.TemporaryDirectory() as tmpdir:
            _ = run_phase3b2_evaluation_suite(output_root=Path(tmpdir))
        after = {str(root): sha256_tree(root) for root in protected_roots}
        self.assertEqual(before, after)
