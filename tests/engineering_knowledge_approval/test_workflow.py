import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_approval.workflow import apply_real_human_decision, generate_real_review_artifacts, run_phase3c3_workflow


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

    def test_blank_human_decision_cannot_materialize_knowledge(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            generated = generate_real_review_artifacts(output_root=root)
            with self.assertRaises(ValueError):
                apply_real_human_decision(generated["template_path"], output_root=root, graph_output_root=root / "graph")

    def test_production_logic_contains_no_invalid_ai_approval_identity(self):
        targets = [
            Path("src/engineering_knowledge_approval/workflow.py"),
            Path("src/engineering_knowledge_approval/validation.py"),
            Path("src/engineering_knowledge_approval/packet_builder.py"),
            Path("src/engineering_graph_retrieval/retrieval.py"),
            Path("src/grounded_engineering_answer/bundle_selection.py"),
        ]
        forbidden = [
            "Codex Validated Reviewer",
            "principal_investigator_delegate",
            "real_recoil_pressure_qualitative_approval_20260729",
        ]
        for path in targets:
            text = path.read_text(encoding="utf-8")
            for token in forbidden:
                self.assertNotIn(token, text, f"{token} leaked into {path}")
