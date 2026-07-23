import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app.streamlit_engineering import GovernedQueryExecutionError, execute_governed_query


class ErrorHandlingTests(unittest.TestCase):
    def test_malformed_snapshot_is_reported_without_raw_stack_trace(self):
        with tempfile.TemporaryDirectory() as tmp:
            graph_root = Path(tmp) / "graph"
            current_dir = graph_root / "current"
            pending_dir = graph_root / "pending"
            rejected_dir = graph_root / "rejected"
            current_dir.mkdir(parents=True, exist_ok=True)
            pending_dir.mkdir(parents=True, exist_ok=True)
            rejected_dir.mkdir(parents=True, exist_ok=True)
            (current_dir / "snapshot.json").write_text("{not-json", encoding="utf-8")
            (pending_dir / "pending_items.json").write_text("[]", encoding="utf-8")
            (rejected_dir / "rejected_items.json").write_text("[]", encoding="utf-8")

            with self.assertRaises(GovernedQueryExecutionError) as ctx:
                execute_governed_query(
                    {"question": "How is recoil pressure modeled?"},
                    graph_output_root=graph_root,
                    retrieval_output_root=Path(tmp) / "retrieval",
                    answer_output_root=Path(tmp) / "answers",
                )
        self.assertIn("could not be loaded", str(ctx.exception))
        self.assertNotIn("Traceback", str(ctx.exception))

    def test_answer_validation_failure_is_wrapped_safely(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("app.streamlit_engineering.validate_grounded_engineering_answer_document", return_value=["bad answer"]):
                with self.assertRaises(GovernedQueryExecutionError) as ctx:
                    execute_governed_query(
                        {"question": "How is recoil pressure modeled?"},
                        graph_output_root=Path("outputs/engineering_knowledge_graph"),
                        retrieval_output_root=Path(tmp) / "retrieval",
                        answer_output_root=Path(tmp) / "answers",
                    )
        self.assertIn("failed validation", str(ctx.exception))
