import tempfile
import unittest
from pathlib import Path

from app.streamlit_engineering import execute_governed_query
from src.grounded_engineering_answer.constants import OUTCOME_NO_APPROVED_KNOWLEDGE

from tests.grounded_engineering_answer.helpers import sha256_tree


class GovernedEmptyGraphTests(unittest.TestCase):
    def test_empty_governed_graph_returns_honest_abstention(self):
        protected_before = sha256_tree(Path("outputs/engineering_knowledge_graph"))
        with tempfile.TemporaryDirectory() as tmp:
            execution = execute_governed_query(
                {"question": "How can I predict pressure for material X at temperature Y?", "show_pending_knowledge": True},
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=Path(tmp) / "retrieval",
                answer_output_root=Path(tmp) / "answers",
            )
        self.assertEqual(OUTCOME_NO_APPROVED_KNOWLEDGE, execution["answer"]["outcome"])
        self.assertEqual(0, execution["graph_status"]["accepted_model_count"])
        self.assertGreaterEqual(execution["graph_status"]["pending_count"], 1)
        self.assertFalse(execution["answer"]["synthetic_evaluation"])
        self.assertIsNone(execution["answer"]["selected_model"])
        self.assertEqual(protected_before, sha256_tree(Path("outputs/engineering_knowledge_graph")))

    def test_output_paths_are_isolated_from_legacy_folders(self):
        with tempfile.TemporaryDirectory() as tmp:
            execution = execute_governed_query(
                {"question": "What inputs are required for this heat-source model?"},
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=Path(tmp) / "retrieval",
                answer_output_root=Path(tmp) / "answers",
            )
        for path in execution["artifact_paths"].values():
            self.assertNotIn("outputs\\retrieval\\", path.lower())
            self.assertNotIn("outputs\\answers\\", path.lower())
