import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_graph.graph_model import GraphSnapshot
from src.engineering_knowledge_graph.materializer import build_synthetic_inputs, run_engineering_graph_materialization
from src.engineering_knowledge_graph.serialization import (
    get_evidence_for_node,
    get_graph_version,
    get_implementation_procedure,
    get_neighbors,
    get_node,
    get_traceability,
)


class GraphModelTests(unittest.TestCase):
    def test_graph_snapshot_round_trip_and_read_only_api(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            accept_items = [item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept"]
            summary = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=accept_items,
                run_label="graph_model_apply",
            )
            self.assertEqual(["engineering_graph_v0001"], summary["graph_versions_created"])
            self.assertEqual("engineering_graph_v0001", get_graph_version(root))
            snapshot_doc = model_to_dict(GraphSnapshot(**{"graph_version": None, "parent_version": None, "snapshot_id": "dummy"}))
            self.assertIn("snapshot_id", snapshot_doc)
            equation_node_id = get_first_equation_node_id(root)
            current_node = get_node(equation_node_id, output_root=root)
            self.assertIsNotNone(current_node)
            copy_node = get_node(equation_node_id, output_root=root)
            copy_node["label"] = "mutated"
            self.assertNotEqual(copy_node["label"], get_node(equation_node_id, output_root=root)["label"])

    def test_traceability_and_related_read_api(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            accept_items = [item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept"]
            run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=accept_items,
                run_label="graph_model_traceability",
            )
            equation_node_id = get_first_equation_node_id(root)
            self.assertTrue(get_neighbors(equation_node_id, output_root=root))
            self.assertTrue(get_evidence_for_node(equation_node_id, output_root=root))
            self.assertTrue(get_implementation_procedure(equation_node_id, output_root=root))
            traceability = get_traceability(equation_node_id, output_root=root)
            self.assertEqual("paper_03", traceability["paper_id"])


def get_first_equation_node_id(root: Path) -> str:
    snapshot = Path(root) / "current" / "snapshot.json"
    import json

    payload = json.loads(snapshot.read_text(encoding="utf-8"))
    for node in payload["nodes"]:
        if node["node_type"] == "EquationModel":
            return node["node_id"]
    raise AssertionError("No equation node found")


if __name__ == "__main__":
    unittest.main()
