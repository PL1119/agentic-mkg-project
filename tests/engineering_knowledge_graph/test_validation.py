import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_graph.materializer import build_synthetic_inputs, run_engineering_graph_materialization
from src.engineering_knowledge_graph.validation import validate_snapshot_integrity
from src.engineering_knowledge_graph.serialization import load_graph_snapshot


class ValidationTests(unittest.TestCase):
    def test_snapshot_integrity_validation(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            item = next(item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept")
            _ = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[item],
                run_label="validation_apply",
            )
            snapshot = load_graph_snapshot(root / "current" / "snapshot.json")
            self.assertEqual([], validate_snapshot_integrity(snapshot))


if __name__ == "__main__":
    unittest.main()
