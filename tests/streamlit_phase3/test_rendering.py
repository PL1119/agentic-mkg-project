import tempfile
import unittest
from pathlib import Path

from app.streamlit_components import build_answer_sections, build_comparison_rows, build_evidence_rows
from app.streamlit_engineering import execute_governed_query
from src.engineering_graph_retrieval.constants import DATA_MODE_SYNTHETIC


class RenderingTests(unittest.TestCase):
    def test_answer_sections_include_key_governed_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            execution = execute_governed_query(
                {
                    "question": "When should this equation not be used?",
                    "material": "SYNTHETIC_ALLOY_A",
                    "comparison_requested": True,
                },
                graph_output_root=Path("outputs/engineering_graph_retrieval/_synthetic_graph_workspace"),
                retrieval_output_root=Path(tmp) / "retrieval",
                answer_output_root=Path(tmp) / "answers",
                data_mode=DATA_MODE_SYNTHETIC,
                developer_allow_synthetic=True,
            )
        titles = [item["title"] for item in build_answer_sections(execution["answer"])]
        self.assertIn("Answer summary", titles)
        self.assertIn("Applicability", titles)
        self.assertIn("Evidence and provenance", titles)
        self.assertIn("Governance status", titles)

    def test_comparison_rows_and_evidence_rows_render_for_synthetic_governed_case(self):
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
        comparison_rows = build_comparison_rows(execution["retrieval_result"], execution["answer"])
        evidence_rows = build_evidence_rows(execution["answer"])
        self.assertTrue(comparison_rows)
        self.assertTrue(evidence_rows)
        self.assertIn("model_name", comparison_rows[0])
        self.assertIn("paper", evidence_rows[0])
