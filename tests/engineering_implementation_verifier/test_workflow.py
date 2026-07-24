import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_implementation_verifier.diagnostics import snapshot_protected_checksums
from src.engineering_implementation_verifier.workflow import run_phase3c2_verification_pilot

from tests.engineering_implementation_verifier.helpers import sha256_file


class WorkflowTests(unittest.TestCase):
    def test_workflow_writes_isolated_outputs(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            summary = run_phase3c2_verification_pilot(root)
            self.assertEqual(12, summary["real_mode"]["proposals_reviewed"])
            self.assertEqual(12, summary["synthetic_mode"]["proposals_reviewed"])
            self.assertTrue((root / "real_evaluation" / "verification_results" / "real_mode_pressure_equation_verification.json").exists())
            self.assertTrue((root / "synthetic_evaluation" / "packets" / "synthetic_mode_pressure_equation_packet.json").exists())
            self.assertTrue((root / "diagnostics" / "protected_file_checksums.json").exists())

    def test_workflow_does_not_modify_phase3c1_proposals(self):
        proposal_path = Path("outputs/engineering_implementer/synthetic_evaluation/proposals/synthetic_mode_pressure_equation_proposal.json")
        before = sha256_file(proposal_path)
        with tempfile.TemporaryDirectory() as tmpdir:
            _ = run_phase3c2_verification_pilot(Path(tmpdir))
        after = sha256_file(proposal_path)
        self.assertEqual(before, after)

    def test_protected_checksum_snapshot_is_stable_across_temp_run(self):
        before = snapshot_protected_checksums()
        with tempfile.TemporaryDirectory() as tmpdir:
            _ = run_phase3c2_verification_pilot(Path(tmpdir))
        after = snapshot_protected_checksums()
        self.assertEqual(before, after)

    def test_real_and_synthetic_summaries_are_separated(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            summary = run_phase3c2_verification_pilot(root)
            self.assertEqual("real_only", summary["real_mode"]["real_vs_synthetic_separation"])
            self.assertEqual("synthetic_only", summary["synthetic_mode"]["real_vs_synthetic_separation"])
            audit = json.loads((root / "diagnostics" / "protected_file_checksums.json").read_text(encoding="utf-8"))
            self.assertEqual(0, audit["comparison"]["changed_count"])
