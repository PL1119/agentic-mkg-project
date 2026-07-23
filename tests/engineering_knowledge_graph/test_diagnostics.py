import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_graph.materializer import build_synthetic_inputs, run_phase3a5_evaluation_suite


class DiagnosticsTests(unittest.TestCase):
    def test_real_and_synthetic_diagnostics_written(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            summary = run_phase3a5_evaluation_suite(output_root=root)
            self.assertEqual(0, summary["real"]["accepted"])
            self.assertGreaterEqual(summary["synthetic"]["accepted"], 1)
            self.assertTrue((root / "diagnostics" / "real_controller_run_summary.json").exists())
            self.assertTrue((root / "diagnostics" / "synthetic_evaluation_summary.json").exists())


if __name__ == "__main__":
    unittest.main()
