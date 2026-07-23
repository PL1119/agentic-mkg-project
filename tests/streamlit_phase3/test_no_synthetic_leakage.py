import tempfile
import unittest
from pathlib import Path

from app.streamlit_engineering import GovernedQueryExecutionError, execute_governed_query


class NoSyntheticLeakageTests(unittest.TestCase):
    def test_synthetic_mode_is_blocked_without_developer_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(GovernedQueryExecutionError) as ctx:
                execute_governed_query(
                    {"question": "How is recoil pressure modeled?"},
                    graph_output_root=Path("outputs/engineering_graph_retrieval/_synthetic_graph_workspace"),
                    retrieval_output_root=Path(tmp) / "retrieval",
                    answer_output_root=Path(tmp) / "answers",
                    data_mode="SYNTHETIC",
                    developer_allow_synthetic=False,
                )
        self.assertIn("disabled", str(ctx.exception))
