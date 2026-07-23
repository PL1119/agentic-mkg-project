import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_graph.materializer import (
    build_change_plan_for_input,
    build_synthetic_inputs,
    run_engineering_graph_materialization,
)


class ChangePlanTests(unittest.TestCase):
    def test_only_accept_is_eligible_for_materialization(self):
        items = build_synthetic_inputs()
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            summary = run_engineering_graph_materialization(output_root=root, input_items=items, run_label="change_plan_dry")
            self.assertEqual(4, summary["eligible_change_plans"])
            self.assertEqual(1, summary["held"])
            self.assertEqual(1, summary["revision_requested"])
            self.assertEqual(1, summary["rejected"])
            self.assertEqual(1, summary["invalid"])

    def test_broken_traceability_blocks_apply(self):
        item = next(item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "broken_traceability")
        from src.engineering_knowledge_graph.materializer import _load_current_snapshot
        with tempfile.TemporaryDirectory() as tmpdir:
            snapshot = _load_current_snapshot(Path(tmpdir))
            plan = build_change_plan_for_input(item, base_snapshot=snapshot, planned_graph_version="engineering_graph_v0001")
            self.assertFalse(plan.eligible_for_apply)
            self.assertTrue(any("broken traceability" in error for error in plan.conflicts))

    def test_stale_base_version_conflict_detected(self):
        item = next(item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept")
        from src.engineering_knowledge_graph.materializer import _load_current_snapshot
        with tempfile.TemporaryDirectory() as tmpdir:
            snapshot = _load_current_snapshot(Path(tmpdir))
            plan = build_change_plan_for_input(
                item,
                base_snapshot=snapshot,
                base_graph_version="engineering_graph_v9999",
                planned_graph_version="engineering_graph_v0001",
            )
            self.assertFalse(plan.eligible_for_apply)
            self.assertIn("stale base graph version conflict detected", plan.conflicts)


if __name__ == "__main__":
    unittest.main()
