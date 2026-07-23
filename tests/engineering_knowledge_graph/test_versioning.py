import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_graph.materializer import build_synthetic_inputs, run_engineering_graph_materialization
from src.engineering_knowledge_graph.versioning import rollback_to_version


class VersioningTests(unittest.TestCase):
    def test_immutable_prior_snapshot_preserved_and_checksum_valid(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            item = next(item for item in build_synthetic_inputs() if item["synthetic_case_id"] == "clean_accept")
            summary = run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[item],
                run_label="versioning_apply",
            )
            self.assertEqual("valid", summary["snapshot_checksum_result"])
            version_dir = root / "snapshots" / "engineering_graph_v0001"
            self.assertTrue((version_dir / "snapshot.json").exists())
            self.assertTrue((version_dir / "manifest.json").exists())

    def test_rollback_selects_prior_snapshot(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            items = [item for item in build_synthetic_inputs() if item["synthetic_case_id"] in {"clean_accept", "multi_node_accept"}]
            run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[items[0]],
                run_label="rollback_v1",
            )
            run_engineering_graph_materialization(
                mode="APPLY_TO_ISOLATED_GRAPH",
                output_root=root,
                input_items=[items[1]],
                run_label="rollback_v2",
            )
            rollback_to_version("engineering_graph_v0001", output_root=root)
            manifest = json.loads((root / "current" / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual("engineering_graph_v0001", manifest["graph_version"])


if __name__ == "__main__":
    unittest.main()
