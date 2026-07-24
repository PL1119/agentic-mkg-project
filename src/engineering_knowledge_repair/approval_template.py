"""Blank human-approval template for Phase 3B5."""

from __future__ import annotations

from .constants import HUMAN_APPROVAL_SCHEMA_VERSION
from .models import HumanDecision, HumanApprovalDecisionTemplate


def build_blank_approval_template(candidate_record_id: str) -> HumanApprovalDecisionTemplate:
    return HumanApprovalDecisionTemplate(
        reviewer_identity="REQUIRED_REVIEWER_ID",
        candidate_record_id=candidate_record_id,
        decision=HumanDecision.HOLD_FOR_MORE_EVIDENCE,
        rationale="REQUIRED",
        reviewed_evidence_ids=[],
        approved_fields=[],
        rejected_fields=[],
        required_limitations=[],
        required_warnings=[],
        unresolved_gaps=[],
        timestamp="REQUIRED_ISO8601_TIMESTAMP",
        schema_version=HUMAN_APPROVAL_SCHEMA_VERSION,
        human_confirmation=True,
    )
