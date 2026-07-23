"""Conservative approval policy for explicit promotion decisions."""

from __future__ import annotations

from typing import Any

from .audit_models import PromotionDecisionKind, ReadinessClass, RecommendedAction
from .evidence_assessment import classify_hold_reasons, split_gaps
from .readiness_scoring import assess_promotion_readiness
from .validation import validate_promotion_decision_document


def validate_decision_semantics(document: dict[str, Any], bundle: dict[str, Any] | None = None) -> list[str]:
    errors = validate_promotion_decision_document(document)
    if not document.get("reviewer"):
        errors.append("reviewer is required")
    if not document.get("reviewer_role"):
        errors.append("reviewer_role is required")
    if document.get("decision") not in {item.value for item in PromotionDecisionKind}:
        errors.append("unsupported decision")
    if document.get("approved_with_limitations") and document.get("decision") != PromotionDecisionKind.APPROVE_WITH_LIMITATIONS.value:
        errors.append("approved_with_limitations may only be true for APPROVE_WITH_LIMITATIONS")
    if bundle is not None and bundle["controller_decision"].get("action") == "REJECT" and document.get("decision") in {
        PromotionDecisionKind.APPROVE.value,
        PromotionDecisionKind.APPROVE_WITH_LIMITATIONS.value,
    }:
        errors.append("rejected source controller decisions cannot be promoted directly")
    if bundle is not None and str(document.get("source_controller_decision_id", "")).startswith("synthetic_"):
        errors.append("synthetic decisions are not allowed in real promotion mode")
    if bundle is not None and document.get("decision") in {
        PromotionDecisionKind.APPROVE.value,
        PromotionDecisionKind.APPROVE_WITH_LIMITATIONS.value,
    }:
        gaps = classify_hold_reasons(bundle)
        blocking, non_blocking = split_gaps(gaps)
        readiness = assess_promotion_readiness(bundle, gaps)
        if blocking:
            errors.append("approval decisions cannot bypass blocking gaps")
        if document.get("decision") == PromotionDecisionKind.APPROVE.value and non_blocking:
            errors.append("APPROVE is not permitted while unresolved limitations remain")
        if (
            document.get("decision") == PromotionDecisionKind.APPROVE_WITH_LIMITATIONS.value
            and not document.get("accepted_limitations")
        ):
            errors.append("APPROVE_WITH_LIMITATIONS requires accepted_limitations")
        if readiness.get("recommended_action") == RecommendedAction.REJECT.value:
            errors.append("rejected readiness assessments cannot be promoted")
    return errors


def recommended_action_is_approval(readiness: dict[str, Any]) -> bool:
    return readiness.get("recommended_action") in {
        RecommendedAction.APPROVE.value,
        RecommendedAction.APPROVE_WITH_LIMITATIONS.value,
    }


def approval_policy_summary(readiness: dict[str, Any], bundle: dict[str, Any]) -> dict[str, Any]:
    blocking = readiness.get("blocking_gaps", [])
    no_identity = not (bundle["record"].get("name") and bundle["record"].get("original_equation"))
    return {
        "eligible_for_human_approval": not blocking and not no_identity,
        "accept_with_limitations_only": readiness.get("readiness_class") == ReadinessClass.READY_WITH_LIMITATIONS.value,
        "blocking_rules": [
            "equation or model identity must be clear",
            "original equation text and provenance must be preserved",
            "critical contradictions and provenance failures block approval",
            "synthetic knowledge is not allowed in real promotion mode",
        ],
    }
