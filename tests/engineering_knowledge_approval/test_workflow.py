import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_approval.workflow import run_phase3c3_workflow


class ApprovalWorkflowTests(unittest.TestCase):
    def test_workflow_generates_real_review_and_synthetic_end_to_end_outputs(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            summary = run_phase3c3_workflow(root)

            self.assertTrue(summary["real_packet_generated"])
            self.assertFalse(summary["real_promotion_eligible"])
            self.assertTrue(summary["real_blank_template_rejected"])
            self.assertTrue(summary["protected_paths_unchanged"])
            self.assertGreaterEqual(summary["synthetic_retrieval_candidate_count"], 1)
            self.assertEqual("SYNTHETIC_EVALUATION_ONLY", summary["synthetic_answer_outcome"])
            self.assertIn(summary["synthetic_implementer_state"], {"SYNTHETIC_EVALUATION_ONLY", "MORE_INFORMATION_REQUIRED", "RECOMMENDED_FOR_VERIFICATION"})
            self.assertIn(summary["synthetic_verification_status"], {"VERIFIED_WITH_LIMITATIONS", "MORE_INFORMATION_REQUIRED", "REVISION_REQUIRED"})

            self.assertTrue((root / "real_review" / "packets" / "temperature_dependent_recoil_pressure_approval_packet.json").exists())
            self.assertTrue((root / "real_review" / "decision_templates" / "temperature_dependent_recoil_pressure_blank_decision.json").exists())
            self.assertTrue((root / "synthetic_evaluation" / "promotion" / "synthetic_temperature_dependent_recoil_pressure_promotion_plan.json").exists())
