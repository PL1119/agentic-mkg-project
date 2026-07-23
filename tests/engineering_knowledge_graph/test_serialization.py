import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_graph.materializer import build_synthetic_inputs, run_engineering_graph_materialization
from src.engineering_knowledge_graph.serialization import list_pending_items, list_rejected_items, load_graph_snapshot


class SerializationTests(unittest.TestCase):
    def test_pending_and_rejected_store_serialization(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            items = [item for item in build_synthetic_inputs() if item["synthetic_case_id"] in {"request_revision", "hold_more_evidence", "reject_case", "malformed_decision"}]
            _ = run_engineering_graph_materialization(output_root=root, input_items=items, run_label="serialization_dry")
            self.assertEqual(2, len(list_pending_items(root)))
            self.assertEqual(2, len(list_rejected_items(root)))

    def test_graph_snapshot_round_trip(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            item = next(item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept")
            _ = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[item],
                run_label="serialization_apply",
            )
            snapshot = load_graph_snapshot(root / "current" / "snapshot.json")
            self.assertEqual("engineering_graph_v0001", snapshot.graph_version)


if __name__ == "__main__":
    unittest.main()
