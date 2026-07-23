"""Promotion decisions and record-correction helpers."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from typing import Any

from .audit_models import PromotionDecision, PromotionDecisionKind, RecordCorrection


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def _timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def generate_promotion_decision_id(proposal_id: str, record_id: str, reviewer: str, decision: str) -> str:
    return f"promotion_decision_{_stable_hash([proposal_id, record_id, reviewer, decision])}"


def generate_correction_id(proposal_id: str, record_id: str, affected_field: str, correction_type: str) -> str:
    return f"record_correction_{_stable_hash([proposal_id, record_id, affected_field, correction_type])}"


def build_promotion_decision(
    *,
    proposal_id: str,
    record_id: str,
    reviewer: str,
    reviewer_role: str,
    decision: str,
    rationale: str,
    source_controller_decision_id: str,
    approved_with_limitations: bool = False,
    accepted_limitations: list[str] | None = None,
    required_warnings: list[str] | None = None,
    required_record_corrections: list[dict[str, Any]] | None = None,
    supporting_verification_ids: list[str] | None = None,
    supporting_evidence_ids: list[str] | None = None,
) -> PromotionDecision:
    return PromotionDecision(
        promotion_decision_id=generate_promotion_decision_id(proposal_id, record_id, reviewer, decision),
        proposal_id=proposal_id,
        record_id=record_id,
        reviewer=reviewer,
        reviewer_role=reviewer_role,
        decision=decision,
        approved_with_limitations=approved_with_limitations,
        accepted_limitations=list(accepted_limitations or []),
        required_warnings=list(required_warnings or []),
        required_record_corrections=list(required_record_corrections or []),
        rationale=rationale,
        supporting_verification_ids=list(supporting_verification_ids or []),
        supporting_evidence_ids=list(supporting_evidence_ids or []),
        source_controller_decision_id=source_controller_decision_id,
        timestamp=_timestamp(),
    )


def build_record_correction(
    *,
    proposal_id: str,
    record_id: str,
    affected_field: str,
    original_value: Any,
    corrected_value: Any,
    correction_type: str,
    reviewer: str,
    reason: str,
    evidence_ids: list[str] | None = None,
    changes_scientific_meaning: bool = False,
) -> RecordCorrection:
    return RecordCorrection(
        correction_id=generate_correction_id(proposal_id, record_id, affected_field, correction_type),
        proposal_id=proposal_id,
        record_id=record_id,
        affected_field=affected_field,
        original_value=original_value,
        corrected_value=corrected_value,
        correction_type=correction_type,
        evidence_ids=list(evidence_ids or []),
        reason=reason,
        reviewer=reviewer,
        timestamp=_timestamp(),
        changes_scientific_meaning=changes_scientific_meaning,
    )
