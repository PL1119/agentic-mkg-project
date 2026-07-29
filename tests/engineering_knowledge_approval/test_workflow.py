import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_approval.workflow import apply_real_human_decision, generate_real_review_artifacts, run_phase3c3_workflow


class ApprovalWorkflowTests(unittest.TestCase):
    def _completed_decision(self, packet: dict, *, decision: str, approved_limitations: list[str] | None = None, required_warnings: list[str] | None = None, requested_revisions: list[str] | None = None) -> dict:
        return {
            "decision_id": f"{packet['candidate_record_id']}_{decision.lower()}",
            "approval_packet_id": packet["approval_packet_id"],
            "candidate_record_id": packet["candidate_record_id"],
            "decision": decision,
            "reviewer_name": "Real Reviewer",
            "reviewer_role": "principal_investigator",
            "decision_timestamp": "2026-07-29T12:00:00Z",
            "rationale": "Lifecycle handling test decision.",
            "approved_fields": ["equation_text"] if decision.startswith("APPROVE") else [],
            "excluded_fields": [],
            "approved_applicability": dict(packet.get("allowed_applicability", {})) if decision.startswith("APPROVE") else {"materials": [], "regimes": [], "operating_conditions": []},
            "approved_limitations": list(approved_limitations or []),
            "required_warnings": list(required_warnings or []),
            "unresolved_nonblocking_items": [],
            "blocking_items": list(packet.get("unresolved_fields", [])) if decision == "APPROVE_WITH_LIMITATIONS" else [],
            "review_date": None,
            "explicit_confirmation": packet["required_confirmation_text"],
            "packet_signature": packet["packet_signature"],
            "schema_version": packet["schema_version"].replace("packet", "decision"),
            "authoritative": True,
            "requested_revisions": list(requested_revisions or []),
        }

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

            self.assertEqual(3, summary["real_candidate_count"])
            self.assertTrue((root / "real_review" / "packets" / "temperature_dependent_recoil_pressure_approval_packet.json").exists())
            self.assertTrue((root / "real_review" / "packets" / "effective_absorptivity_model_approval_packet.json").exists())
            self.assertTrue((root / "real_review" / "packets" / "porosity_response_surface_approval_packet.json").exists())
            self.assertTrue((root / "real_review" / "decision_templates" / "temperature_dependent_recoil_pressure_blank_decision.json").exists())
            self.assertTrue((root / "synthetic_evaluation" / "promotion" / "synthetic_temperature_dependent_recoil_pressure_promotion_plan.json").exists())

    def test_blank_human_decision_cannot_materialize_knowledge(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            generated = generate_real_review_artifacts(output_root=root)
            with self.assertRaises(ValueError):
                apply_real_human_decision(generated["template_path"], output_root=root, graph_output_root=root / "graph")

    def test_generate_real_review_artifacts_supports_multiple_pending_models(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            generated = generate_real_review_artifacts(output_root=root, graph_output_root=root / "graph")
            self.assertEqual(3, generated["generated_count"])
            self.assertEqual(3, generated["status_summary"]["pending_count"])
            self.assertEqual(0, generated["status_summary"]["approved_count"])
            self.assertTrue((root / "real_review" / "summaries" / "approval_status_summary.json").exists())

    def test_reject_and_revision_decisions_are_recorded_without_materialization(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "approval"
            generated = generate_real_review_artifacts(output_root=root, graph_output_root=root / "graph")
            reject_artifact = next(item for item in generated["artifacts"] if item["slug"] == "effective_absorptivity_model")
            revision_artifact = next(item for item in generated["artifacts"] if item["slug"] == "porosity_response_surface")
            reject_decision = self._completed_decision(reject_artifact["packet"], decision="REJECT")
            revision_decision = self._completed_decision(
                revision_artifact["packet"],
                decision="REQUEST_REVISION",
                requested_revisions=["Clarify the missing operating envelope before any approval."],
            )
            reject_path = root / "reject_decision.json"
            revision_path = root / "revision_decision.json"
            reject_path.write_text(__import__("json").dumps(reject_decision), encoding="utf-8")
            revision_path.write_text(__import__("json").dumps(revision_decision), encoding="utf-8")

            reject_result = apply_real_human_decision(reject_path, output_root=root, graph_output_root=root / "graph")
            revision_result = apply_real_human_decision(revision_path, output_root=root, graph_output_root=root / "graph")

            self.assertIsNone(reject_result["graph_version"])
            self.assertIsNone(revision_result["graph_version"])
            self.assertIsNone(reject_result["promotion_plan_path"])
            self.assertIsNone(revision_result["promotion_plan_path"])

            updated = generate_real_review_artifacts(output_root=root, graph_output_root=root / "graph")
            self.assertEqual(1, updated["status_summary"]["rejected_count"])
            self.assertEqual(1, updated["status_summary"]["revision_requested_count"])
            self.assertEqual(1, updated["status_summary"]["pending_count"])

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
