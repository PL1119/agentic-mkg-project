import tempfile
import unittest
from pathlib import Path

from app.streamlit_engineering import execute_governed_query
from src.grounded_engineering_answer.constants import OUTCOME_NO_APPROVED_KNOWLEDGE

from tests.grounded_engineering_answer.helpers import sha256_tree


class PendingCandidateTransparencyStreamlitTests(unittest.TestCase):
    def test_real_governed_abstention_includes_pending_candidates_and_isolated_artifacts(self):
        protected_before = sha256_tree(Path("outputs/engineering_knowledge_graph"))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            execution = execute_governed_query(
                {
                    "question": "How is recoil pressure modeled?",
                    "material": "Ti-6Al-4V",
                    "operating_condition": "laser powder bed fusion",
                    "known_inputs_text": "laser power, scan speed",
                    "show_pending_knowledge": True,
                    "maximum_pending_candidates": 3,
                    "pending_status_filter": "all",
                },
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=root / "retrieval",
                answer_output_root=root / "answers",
                transparency_output_root=root / "transparency",
            )
            self.assertEqual(OUTCOME_NO_APPROVED_KNOWLEDGE, execution["answer"]["outcome"])
            self.assertEqual(0, execution["graph_status"]["accepted_model_count"])
            self.assertGreaterEqual(len(execution["pending_candidates"]), 1)
            self.assertIsNotNone(execution["transparency"])
            self.assertTrue(
                all(candidate["authoritative"] is False for candidate in execution["pending_candidates"])
            )
            self.assertTrue(
                all("Informational only" in candidate["labels"] for candidate in execution["pending_candidates"])
            )
            self.assertTrue(
                Path(execution["artifact_paths"]["transparency_summary_path"]).is_file()
            )
            self.assertTrue(
                Path(execution["artifact_paths"]["transparency_candidates_path"]).is_file()
            )
            self.assertTrue(
                str(execution["artifact_paths"]["transparency_summary_path"]).startswith(str(root / "transparency"))
            )
            self.assertTrue(
                str(execution["artifact_paths"]["transparency_candidates_path"]).startswith(str(root / "transparency"))
            )
        self.assertEqual(protected_before, sha256_tree(Path("outputs/engineering_knowledge_graph")))

    def test_pending_candidate_limit_and_filter_are_applied(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            execution = execute_governed_query(
                {
                    "question": "How is recoil pressure modeled?",
                    "show_pending_knowledge": True,
                    "maximum_pending_candidates": 1,
                    "pending_status_filter": "hold_for_more_evidence",
                },
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=root / "retrieval",
                answer_output_root=root / "answers",
                transparency_output_root=root / "transparency",
            )
        self.assertEqual(1, len(execution["pending_candidates"]))
        self.assertEqual(
            "HOLD_FOR_MORE_EVIDENCE",
            execution["pending_candidates"][0]["controller_decision"],
        )
        self.assertGreaterEqual(execution["transparency"]["total_candidate_count"], 1)

    def test_pending_candidates_can_be_disabled_without_affecting_abstention(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            execution = execute_governed_query(
                {
                    "question": "How is recoil pressure modeled?",
                    "show_pending_knowledge": False,
                },
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=root / "retrieval",
                answer_output_root=root / "answers",
                transparency_output_root=root / "transparency",
            )
        self.assertEqual(OUTCOME_NO_APPROVED_KNOWLEDGE, execution["answer"]["outcome"])
        self.assertEqual([], execution["pending_candidates"])
        self.assertIsNone(execution["transparency"])
        self.assertNotIn("transparency_summary_path", execution["artifact_paths"])
