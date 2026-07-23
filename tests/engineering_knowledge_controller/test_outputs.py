import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_controller import run_offline_controller_pilot


class ControllerOutputTests(unittest.TestCase):
    def test_output_artifacts_are_written(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            summary = run_offline_controller_pilot(output_root=root)
            self.assertEqual(12, summary["reviewed_proposals"])
            self.assertTrue((root / "packets").exists())
            self.assertTrue((root / "decisions").exists())
            self.assertTrue((root / "recommendation_reports" / "controller_recommendation_report.md").exists())
            self.assertTrue((root / "diagnostics" / "summary.json").exists())
            self.assertTrue((root / "traceability").exists())
            saved_summary = json.loads((root / "diagnostics" / "summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["held"], saved_summary["held"])


if __name__ == "__main__":
    unittest.main()
