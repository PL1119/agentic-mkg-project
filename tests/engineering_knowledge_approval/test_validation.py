import unittest

from src.engineering_knowledge_approval.packet_builder import build_human_approval_packet, build_synthetic_candidate_context, load_real_candidate_context
from src.engineering_knowledge_approval.validation import validate_human_approval_decision, validate_human_approval_packet
from src.engineering_knowledge_approval.workflow import build_blank_human_decision_template


class ApprovalValidationTests(unittest.TestCase):
    def test_real_packet_validates_and_blank_template_is_rejected(self):
        packet = build_human_approval_packet(load_real_candidate_context())
        self.assertEqual([], validate_human_approval_packet(packet))
        template = build_blank_human_decision_template(packet)
        errors = validate_human_approval_decision(template, packet=packet)
        self.assertTrue(errors)
        self.assertTrue(any("authoritative must be true" in item for item in errors))

    def test_synthetic_packet_accepts_completed_decision(self):
        packet = build_human_approval_packet(build_synthetic_candidate_context(), data_mode="SYNTHETIC")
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
        self.assertEqual([], validate_human_approval_decision(decision, packet=packet, mode="SYNTHETIC"))

    def test_applicability_broadening_is_rejected(self):
        packet = build_human_approval_packet(build_synthetic_candidate_context(), data_mode="SYNTHETIC")
        decision = {
            "decision_id": "synthetic_decision",
            "approval_packet_id": packet["approval_packet_id"],
            "candidate_record_id": packet["candidate_record_id"],
            "decision": "APPROVE",
            "reviewer_name": "Synthetic Reviewer",
            "reviewer_role": "synthetic_test_only",
            "decision_timestamp": "2026-07-24T12:00:00Z",
            "rationale": "Synthetic approval fixture.",
            "approved_fields": ["equation_text"],
            "excluded_fields": [],
            "approved_applicability": {"materials": ["SYNTHETIC_ALLOY_Z"], "regimes": [], "operating_conditions": []},
            "approved_limitations": [],
            "required_warnings": list(packet["required_warning_candidates"]),
            "unresolved_nonblocking_items": [],
            "blocking_items": [],
            "review_date": None,
            "explicit_confirmation": packet["required_confirmation_text"],
            "packet_signature": packet["packet_signature"],
            "schema_version": packet["schema_version"].replace("packet", "decision"),
            "authoritative": True,
        }
        errors = validate_human_approval_decision(decision, packet=packet, mode="SYNTHETIC")
        self.assertTrue(any("approved_applicability.materials" in item for item in errors))

    def test_real_limited_approval_can_match_predeclared_qualitative_option(self):
        packet = build_human_approval_packet(load_real_candidate_context())
        option = next(item for item in packet["scientifically_defensible_approve_with_limitations_options"] if item["option_id"] == "qualitative_source_scoped_only")
        decision = {
            "decision_id": "real_qualitative_recoil_pressure_decision",
            "approval_packet_id": packet["approval_packet_id"],
            "candidate_record_id": packet["candidate_record_id"],
            "decision": "APPROVE_WITH_LIMITATIONS",
            "reviewer_name": "Real Reviewer",
            "reviewer_role": "principal_investigator",
            "decision_timestamp": "2026-07-29T12:00:00Z",
            "rationale": "Approve for source-scoped qualitative governed retrieval only, without authorizing numerical use.",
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
        self.assertEqual([], validate_human_approval_decision(decision, packet=packet))

    def test_automated_reviewer_identity_is_rejected(self):
        packet = build_human_approval_packet(load_real_candidate_context())
        option = next(item for item in packet["scientifically_defensible_approve_with_limitations_options"] if item["option_id"] == "qualitative_source_scoped_only")
        decision = {
            "decision_id": "automated_decision",
            "approval_packet_id": packet["approval_packet_id"],
            "candidate_record_id": packet["candidate_record_id"],
            "decision": "APPROVE_WITH_LIMITATIONS",
            "reviewer_name": "Automated Reviewer",
            "reviewer_role": "Codex system",
            "decision_timestamp": "2026-07-29T12:00:00Z",
            "rationale": "Not valid.",
            "approved_fields": ["equation_text"],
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
        errors = validate_human_approval_decision(decision, packet=packet)
        self.assertTrue(any("explicit human reviewer" in item for item in errors))
