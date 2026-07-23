"""Deterministic readiness scoring and recommended-action policy."""

from __future__ import annotations

from typing import Any

from src.engineering_knowledge import model_to_dict

from .audit_models import PromotionReadinessAssessment, ReadinessClass, RecommendedAction
from .evidence_assessment import split_gaps


def _category_status_map(bundle: dict[str, Any]) -> dict[str, str]:
    return {
        item.get("category", ""): item.get("status", "")
        for item in bundle["verification_result"].get("category_results", [])
    }


def _score_bundle(bundle: dict[str, Any], blocking: list[dict[str, Any]], non_blocking: list[dict[str, Any]]) -> tuple[int, dict[str, int]]:
    breakdown = {
        "identity": 20 if bundle["record"].get("original_equation") or bundle["record"].get("name") else 0,
        "evidence": 20 if bundle["record"].get("evidence") else 0,
        "provenance": 15 if bundle["record"].get("provenance", {}).get("paper_id") else 0,
        "variables": 10 if bundle["record"].get("variables") else 0,
        "implementation": 10 if bundle["record"].get("implementation_procedure") else 0,
        "assumptions": 5 if bundle["record"].get("assumptions") else 0,
        "applicability": 5 if bundle["record"].get("applicable_materials") or bundle["record"].get("applicable_regimes") else 0,
        "validity": 5 if bundle["record"].get("validity_conditions") or bundle["record"].get("validity_ranges") else 0,
        "invalidity": 5 if bundle["record"].get("invalidity_conditions") else 0,
        "controller_traceability": 5 if bundle["controller_decision"].get("decision_id") else 0,
    }
    score = sum(breakdown.values()) - (15 * len(blocking)) - (4 * len(non_blocking))
    return max(0, min(100, score)), breakdown


def assess_promotion_readiness(bundle: dict[str, Any], gaps: list[dict[str, Any]]) -> dict[str, Any]:
    blocking, non_blocking = split_gaps(gaps)
    status_map = _category_status_map(bundle)
    score, breakdown = _score_bundle(bundle, blocking, non_blocking)

    if any(gap["category"] == "CONTRADICTION" for gap in blocking):
        readiness_class = ReadinessClass.REJECT_RECOMMENDED.value
        action = RecommendedAction.REJECT.value
    elif any(gap["category"] == "DUPLICATE_OR_OVERLAPPING_RECORD" for gap in gaps):
        readiness_class = ReadinessClass.DUPLICATE_REVIEW_REQUIRED.value
        action = RecommendedAction.DUPLICATE.value
    elif blocking:
        readiness_class = ReadinessClass.MORE_EVIDENCE_REQUIRED.value
        action = RecommendedAction.HOLD_FOR_MORE_EVIDENCE.value
    elif score >= 80 and len(non_blocking) <= 2:
        readiness_class = ReadinessClass.READY_FOR_HUMAN_APPROVAL.value
        action = RecommendedAction.APPROVE.value
    elif score >= 60:
        readiness_class = ReadinessClass.READY_WITH_LIMITATIONS.value
        action = RecommendedAction.APPROVE_WITH_LIMITATIONS.value
    elif bundle["controller_decision"].get("requested_revisions"):
        readiness_class = ReadinessClass.REVISION_REQUIRED.value
        action = RecommendedAction.REQUEST_REVISION.value
    else:
        readiness_class = ReadinessClass.MORE_EVIDENCE_REQUIRED.value
        action = RecommendedAction.HOLD_FOR_MORE_EVIDENCE.value

    assessment = PromotionReadinessAssessment(
        proposal_id=bundle["proposal_id"],
        record_id=bundle["record_id"],
        scientific_completeness="bounded" if score >= 60 else "incomplete",
        evidence_completeness="complete" if bundle["record"].get("evidence") else "incomplete",
        provenance_completeness="complete" if bundle["record"].get("provenance", {}).get("paper_id") else "incomplete",
        transcription_status=status_map.get("TRANSCRIPTION", "unknown"),
        variable_definition_status=status_map.get("VARIABLE_DEFINITION", "unknown"),
        unit_status=status_map.get("UNIT", "unknown"),
        dimensional_status=status_map.get("DIMENSIONAL", "unknown"),
        assumption_status=status_map.get("ASSUMPTION", "unknown"),
        applicability_status="/".join(
            filter(
                None,
                [status_map.get("MATERIAL_APPLICABILITY"), status_map.get("REGIME_APPLICABILITY")],
            )
        )
        or "unknown",
        validity_status=status_map.get("VALIDITY_RANGE", "unknown"),
        invalidity_status=status_map.get("INVALIDITY", "unknown"),
        implementation_status=status_map.get("IMPLEMENTATION", "unknown"),
        verification_status=bundle["verification_result"].get("overall_status", "unknown"),
        governance_status=bundle["controller_decision"].get("action", "unknown"),
        blocking_gaps=blocking,
        non_blocking_limitations=non_blocking,
        readiness_class=readiness_class,
        readiness_score=score,
        score_breakdown=breakdown,
        recommended_action=action,
        requires_human_review=True,
    )
    return model_to_dict(assessment)
