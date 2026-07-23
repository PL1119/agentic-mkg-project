import tempfile
import unittest
from pathlib import Path

from app.streamlit_engineering import build_governed_query_text, execute_governed_query
from src.engineering_graph_retrieval.constants import DATA_MODE_SYNTHETIC
from src.grounded_engineering_answer.constants import OUTCOME_SYNTHETIC_EVALUATION_ONLY


class GovernedQueryFlowTests(unittest.TestCase):
    def test_governed_query_preserves_original_language_and_enriches_query(self):
        form_state = {
            "question": "How is recoil pressure modeled?",
            "material": "SYNTHETIC_ALLOY_A",
            "operating_condition": "1200 K",
            "known_inputs_text": "ambient pressure, beam radius",
            "implementation_requested": True,
        }
        enriched = build_governed_query_text(
            {
                **form_state,
                "known_inputs": ["ambient pressure", "beam radius"],
                "task_type": "implementation_guidance",
            }
        )
        self.assertIn("How is recoil pressure modeled?", enriched)
        self.assertIn("Material: SYNTHETIC_ALLOY_A.", enriched)
        self.assertIn("Operating condition: 1200 K.", enriched)
        self.assertIn("Known inputs: ambient pressure, beam radius.", enriched)

    def test_explicit_synthetic_ui_test_can_render_selected_model(self):
        with tempfile.TemporaryDirectory() as tmp:
            execution = execute_governed_query(
                {
                    "question": "How is recoil pressure modeled?",
                    "material": "SYNTHETIC_ALLOY_A",
                    "comparison_requested": True,
                    "maximum_models": 2,
                },
                graph_output_root=Path("outputs/engineering_graph_retrieval/_synthetic_graph_workspace"),
                retrieval_output_root=Path(tmp) / "retrieval",
                answer_output_root=Path(tmp) / "answers",
                data_mode=DATA_MODE_SYNTHETIC,
                developer_allow_synthetic=True,
            )
        self.assertEqual(OUTCOME_SYNTHETIC_EVALUATION_ONLY, execution["answer"]["outcome"])
        self.assertTrue(execution["answer"]["synthetic_evaluation"])
        self.assertIsNotNone(execution["selected_model"])
        self.assertGreaterEqual(execution["retrieval_result"]["eligible_candidate_count"], 1)

    def test_real_governed_answer_preserves_original_query(self):
        with tempfile.TemporaryDirectory() as tmp:
            execution = execute_governed_query(
                {
                    "question": "How can I predict pressure for material X at temperature Y?",
                    "material": "material X",
                    "operating_condition": "temperature Y",
                },
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=Path(tmp) / "retrieval",
                answer_output_root=Path(tmp) / "answers",
            )
        self.assertEqual(
            "How can I predict pressure for material X at temperature Y?",
            execution["answer"]["original_user_query"],
        )
