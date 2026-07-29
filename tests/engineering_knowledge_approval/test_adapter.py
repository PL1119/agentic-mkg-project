import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_approval.adapter import build_promotion_plan_from_human_approval
from src.engineering_knowledge_approval.packet_builder import build_human_approval_packet, build_synthetic_candidate_context, load_real_candidate_context


class ApprovalAdapterTests(unittest.TestCase):
    def test_synthetic_approval_builds_eligible_promotion_plan(self):
        context = build_synthetic_candidate_context()
        packet = build_human_approval_packet(context, data_mode="SYNTHETIC")
        decision = {
            "decision_id": "synthetic_decision",
            "approval_packet_id": packet["approval_packet_id"],
            "candidate_record_id": packet["candidate_record_id"],
            "decision": "APPROVE_WITH_LIMITATIONS",
            "reviewer_name": "Synthetic Reviewer",
            "reviewer_role": "synthetic_test_only",
            "decision_timestamp": "2026-07-24T12:00:00Z",
            "rationale": "Synthetic approval fixture.",
            "approved_fields": ["equation_text"],
            "excluded_fields": [],
            "approved_applicability": dict(packet["allowed_applicability"]),
            "approved_limitations": ["SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE"],
            "required_warnings": list(packet["required_warning_candidates"]),
            "unresolved_nonblocking_items": [],
            "blocking_items": [],
            "review_date": None,
            "explicit_confirmation": packet["required_confirmation_text"],
            "packet_signature": packet["packet_signature"],
            "schema_version": packet["schema_version"].replace("packet", "decision"),
            "authoritative": True,
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            promotion_decision, plan = build_promotion_plan_from_human_approval(
                packet,
                decision,
                bundle=context["bundle"],
                graph_output_root=Path(tmpdir),
            )
        self.assertEqual("APPROVE_WITH_LIMITATIONS", promotion_decision["decision"])
        self.assertTrue(plan["eligible_for_apply"])
        self.assertEqual(packet["approval_packet_id"], promotion_decision["approval_packet_id"])

    def test_real_qualitative_limited_approval_builds_eligible_promotion_plan(self):
        context = load_real_candidate_context()
        packet = build_human_approval_packet(context)
        option = next(item for item in packet["scientifically_defensible_approve_with_limitations_options"] if item["option_id"] == "qualitative_source_scoped_only")
        decision = {
            "decision_id": "real_decision",
            "approval_packet_id": packet["approval_packet_id"],
            "candidate_record_id": packet["candidate_record_id"],
            "decision": "APPROVE_WITH_LIMITATIONS",
            "reviewer_name": "Real Reviewer",
            "reviewer_role": "principal_investigator",
            "decision_timestamp": "2026-07-29T12:00:00Z",
            "rationale": "Approve for source-scoped qualitative governed retrieval only.",
            "approved_fields": ["equation_text", "physical_meaning", "variables", "required_inputs", "outputs"],
            "excluded_fields": [],
            "approved_applicability": dict(packet["allowed_applicability"]),
            "approved_limitations": list(option["approved_limitations"]),
            "required_warnings": list(option["required_warnings"]),
            "unresolved_nonblocking_items": [],
            "blocking_items": list(option["still_blocked_by"]),
            "review_date": None,
            "explicit_confirmation": packet["required_confirmation_text"],
            "packet_signature": packet["packet_signature"],
            "schema_version": packet["schema_version"].replace("packet", "decision"),
            "authoritative": True,
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            promotion_decision, plan = build_promotion_plan_from_human_approval(
                packet,
                decision,
                bundle=context["bundle"],
                graph_output_root=Path(tmpdir),
            )
        self.assertEqual("APPROVE_WITH_LIMITATIONS", promotion_decision["decision"])
        self.assertTrue(plan["eligible_for_apply"])

    def test_rejected_human_decision_does_not_produce_promotion_plan(self):
        context = load_real_candidate_context()
        packet = build_human_approval_packet(context)
        decision = {
            "decision_id": "human_reject_decision",
            "approval_packet_id": packet["approval_packet_id"],
            "candidate_record_id": packet["candidate_record_id"],
            "decision": "REJECT",
            "reviewer_name": "Real Reviewer",
            "reviewer_role": "principal_investigator",
            "decision_timestamp": "2026-07-29T12:00:00Z",
            "rationale": "Scientific constraints remain unresolved for approval.",
            "approved_fields": [],
            "excluded_fields": [],
            "approved_applicability": {"materials": [], "regimes": [], "operating_conditions": []},
            "approved_limitations": [],
            "required_warnings": [],
            "unresolved_nonblocking_items": [],
            "blocking_items": [],
            "review_date": None,
            "explicit_confirmation": packet["required_confirmation_text"],
            "packet_signature": packet["packet_signature"],
            "schema_version": packet["schema_version"].replace("packet", "decision"),
            "authoritative": True,
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            promotion_decision, plan = build_promotion_plan_from_human_approval(
                packet,
                decision,
                bundle=context["bundle"],
                graph_output_root=Path(tmpdir),
            )
        self.assertIsNone(promotion_decision)
        self.assertIsNone(plan)
