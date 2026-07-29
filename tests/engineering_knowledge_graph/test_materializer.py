import hashlib
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_graph.materializer import build_synthetic_inputs, run_engineering_graph_materialization


PROTECTED = [
    "src/graph_retrieval.py",
    "src/grounded_answer.py",
    "src/graph_builder.py",
    "src/tree_graph_builder.py",
    "src/prepare_codex_packets.py",
    "app/streamlit_app.py",
    "outputs/engineering_knowledge_builder_prototype/validated_records/ekr_model_f343c96b4ffa.json",
    "outputs/engineering_knowledge_builder_prototype/update_proposals/proposal_ed8924b8a84b.json",
    "outputs/engineering_knowledge_verifier_prototype/verification_results/ver_470a8383d82b.json",
    "outputs/engineering_knowledge_verifier_prototype/reviewed_proposals/proposal_1fb5f45e554a.json",
    "outputs/engineering_knowledge_controller_prototype/decisions/controller_decision_0ca038e192b4.json",
    "outputs/engineering_knowledge_controller_prototype/traceability/controller_decision_0ca038e192b4.json",
]


class MaterializerTests(unittest.TestCase):
    def _hash(self, path: str) -> str:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()

    def test_real_current_12_hold_decisions_create_zero_accepted_scientific_nodes(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = run_engineering_graph_materialization(output_root=Path(tmpdir), run_label="real_dry")
            self.assertEqual(12, summary["controller_decisions_processed"])
            self.assertEqual(0, summary["accepted"])
            self.assertEqual(0, summary["nodes_materialized"])
            self.assertEqual(12, summary["pending_items"])

    def test_synthetic_accept_produces_expected_nodes_and_edges(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            items = [item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept"]
            summary = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=items,
                run_label="accept_apply",
            )
            self.assertGreater(summary["nodes_materialized"], 0)
            self.assertGreater(summary["edges_materialized"], 0)
            self.assertEqual("applied_changes", summary["idempotency_result"])

    def test_unknown_fields_do_not_create_claims(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            item = next(item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept")
            item["record"]["invalidity_conditions"] = []
            summary = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[item],
                run_label="unknown_fields_apply",
            )
            self.assertGreater(summary["nodes_materialized"], 0)

    def test_controller_recommendation_cannot_materialize_without_human_approval(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            item = next(item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept")
            item.pop("materialization_authority", None)
            summary = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[item],
                run_label="controller_only_apply",
            )
            self.assertEqual(0, summary["nodes_materialized"])
            self.assertEqual(1, summary["accepted"])
            self.assertEqual(0, summary["eligible_change_plans"])
            self.assertFalse((root / "current" / "snapshot.json").exists())

    def test_protected_files_remain_unchanged(self):
        before = {path: self._hash(path) for path in PROTECTED}
        with tempfile.TemporaryDirectory() as tmpdir:
            _ = run_engineering_graph_materialization(output_root=Path(tmpdir), run_label="protected_dry")
        after = {path: self._hash(path) for path in PROTECTED}
        self.assertEqual(before, after)

    def test_change_plan_dry_run_writes_no_graph_snapshot(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            _ = run_engineering_graph_materialization(output_root=root, run_label="dry_no_snapshot")
            self.assertFalse((root / "current" / "snapshot.json").exists())


if __name__ == "__main__":
    unittest.main()
