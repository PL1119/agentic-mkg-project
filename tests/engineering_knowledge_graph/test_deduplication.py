import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_graph.materializer import build_synthetic_inputs, run_engineering_graph_materialization


class DeduplicationTests(unittest.TestCase):
    def test_exact_duplicate_application_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            item = next(item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept")
            summary_1 = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[item],
                run_label="dedupe_apply_1",
            )
            summary_2 = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[item],
                run_label="dedupe_apply_2",
            )
            self.assertEqual(["engineering_graph_v0001"], summary_1["graph_versions_created"])
            self.assertEqual([], summary_2["graph_versions_created"])
            self.assertEqual("no_eligible_changes", summary_2["idempotency_result"])

    def test_uncertain_equation_similarity_is_flagged_not_merged(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            items = [item for item in build_synthetic_inputs() if item["synthetic_case_id"] in {"clean_accept", "multi_node_accept"}]
            _ = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[items[0]],
                run_label="dedupe_seed",
            )
            items[1]["record"]["normalized_equation"] = items[0]["record"]["normalized_equation"]
            items[1]["record"]["canonical_equation_key"] = "synthetic_candidate_key"
            summary = run_engineering_graph_materialization(output_root=root, input_items=[items[1]], run_label="dedupe_flag")
            self.assertGreaterEqual(summary["potential_duplicates_flagged"], 1)

    def test_source_scoped_equations_remain_separate_across_papers(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            items = [item for item in build_synthetic_inputs() if item["synthetic_case_id"] in {"clean_accept", "multi_node_accept"}]
            items[1]["record"]["normalized_equation"] = items[0]["record"]["normalized_equation"]
            summary = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=items,
                run_label="source_scoped_apply",
            )
            self.assertEqual(2, summary["accepted"])
            payload = json.loads((root / "current" / "snapshot.json").read_text(encoding="utf-8"))
            equation_nodes = [node for node in payload["nodes"] if node["node_type"] == "EquationModel"]
            self.assertEqual(2, len(equation_nodes))


if __name__ == "__main__":
    unittest.main()
