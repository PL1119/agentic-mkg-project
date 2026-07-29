"""Deterministic support-bundle selection for grounded engineering answers."""

from __future__ import annotations

from typing import Any

from .constants import (
    RECOMMENDATION_ALTERNATIVE,
    RECOMMENDATION_INSUFFICIENT_INFORMATION,
    RECOMMENDATION_NO_SELECTION,
    RECOMMENDATION_NOT_RECOMMENDED,
    RECOMMENDATION_POTENTIALLY_SUITABLE,
    RECOMMENDATION_RECOMMENDED,
    REAL_EXECUTION_MODE,
)


def _critical_missing_missing_info(bundle: dict[str, Any]) -> bool:
    required = {item.get("label") or item.get("name") or item.get("symbol") for item in bundle.get("required_inputs", [])}
    known = set(bundle.get("score_breakdown", {}).get("matched_fields", {}).get("inputs", []))
    if not required:
        return False
    return not bool(required & known)


def _bundle_recommendation_state(bundle: dict[str, Any], *, execution_mode: str) -> tuple[str, list[str]]:
    reasons: list[str] = []
    applicability = bundle.get("applicability_judgment", {}).get("classification", "insufficient_information")
    governance = bundle.get("governance_summary", {})
    verification = bundle.get("verification_summary", {})
    matched_fields = bundle.get("score_breakdown", {}).get("matched_fields", {})
    lexical_score = float(bundle.get("score_breakdown", {}).get("component_scores", {}).get("lexical_relevance", 0.0))
    if execution_mode == REAL_EXECUTION_MODE and bundle.get("synthetic_evaluation"):
        return RECOMMENDATION_NOT_RECOMMENDED, ["Synthetic knowledge cannot be selected in real governed mode."]
    if not governance.get("accepted_materialized") or not governance.get("active", False):
        return RECOMMENDATION_NOT_RECOMMENDED, ["Bundle is not backed by active accepted governed knowledge."]
    disqualifying = bundle.get("applicability_judgment", {}).get("disqualifying_conditions", [])
    if disqualifying:
        return RECOMMENDATION_NOT_RECOMMENDED, list(disqualifying)
    if verification.get("overall_status") == "rejected":
        return RECOMMENDATION_NOT_RECOMMENDED, ["Verification status blocks recommendation."]
    if lexical_score < 0.02 and not any(matched_fields.get(key) for key in ("target_quantities", "materials", "regimes", "inputs")):
        return RECOMMENDATION_NOT_RECOMMENDED, ["Bundle does not match the user query strongly enough to support a grounded engineering answer."]
    if applicability == "applicable" and bundle.get("evidence") and not _critical_missing_missing_info(bundle):
        reasons.append("Bundle is governed, evidence-backed, and not explicitly incompatible with the query.")
        return RECOMMENDATION_RECOMMENDED, reasons
    if applicability == "insufficient_information":
        reasons.append("Bundle may be relevant, but applicability evidence remains incomplete.")
        return RECOMMENDATION_INSUFFICIENT_INFORMATION, reasons
    if _critical_missing_missing_info(bundle):
        reasons.append("Critical inputs are not yet sufficiently represented for direct use.")
        return RECOMMENDATION_POTENTIALLY_SUITABLE, reasons
    return RECOMMENDATION_POTENTIALLY_SUITABLE, ["Bundle is relevant but not strong enough for full recommendation."]


def select_engineering_support_bundles(request, retrieval_result: dict[str, Any]) -> dict[str, Any]:
    selected: list[dict[str, Any]] = []
    alternatives: list[dict[str, Any]] = []
    skipped: list[dict[str, Any]] = []
    reasoning: list[str] = []

    bundles = list(retrieval_result.get("support_bundles", []))
    bundles.sort(
        key=lambda item: (
            0 if item.get("applicability_judgment", {}).get("classification") == "applicable" else 1,
            -float(item.get("score_breakdown", {}).get("total_score", 0.0)),
            item.get("bundle_id", ""),
        )
    )
    query_task_type = request.engineering_query.get("requested_task_type", "")
    for bundle in bundles:
        state, reasons = _bundle_recommendation_state(bundle, execution_mode=request.execution_mode)
        if (
            state == RECOMMENDATION_INSUFFICIENT_INFORMATION
            and query_task_type == "find_equation"
            and bundle.get("equation")
            and bundle.get("evidence")
            and bundle.get("governance_summary", {}).get("accepted_materialized")
            and not bundle.get("applicability_judgment", {}).get("disqualifying_conditions")
        ):
            state = RECOMMENDATION_RECOMMENDED
            reasons = ["Bundle is approved and evidence-backed for source-scoped equation identification, but not for unrestricted numerical use."]
        item = {
            "bundle_id": bundle.get("bundle_id"),
            "candidate_node_id": bundle.get("candidate_node_id"),
            "candidate_name": bundle.get("candidate_name"),
            "recommendation_state": state,
            "reasons": reasons,
        }
        if state == RECOMMENDATION_RECOMMENDED and len(selected) < request.maximum_models_to_discuss:
            selected.append(item)
            reasoning.extend(reasons)
        elif state in {RECOMMENDATION_POTENTIALLY_SUITABLE, RECOMMENDATION_INSUFFICIENT_INFORMATION} and len(alternatives) < request.maximum_models_to_discuss:
            item["recommendation_state"] = RECOMMENDATION_ALTERNATIVE if state == RECOMMENDATION_POTENTIALLY_SUITABLE else state
            alternatives.append(item)
        else:
            skipped.append(item)

    if not selected and alternatives:
        best_alt = alternatives[0]
        if best_alt["recommendation_state"] == RECOMMENDATION_ALTERNATIVE:
            best_alt["recommendation_state"] = RECOMMENDATION_POTENTIALLY_SUITABLE
    if not selected and not alternatives:
        reasoning.append("No support bundle satisfied the governed recommendation policy.")

    return {
        "selected": selected,
        "alternatives": alternatives,
        "skipped": skipped,
        "selection_reasoning": reasoning,
        "selection_outcome": RECOMMENDATION_NO_SELECTION if not selected else selected[0]["recommendation_state"],
    }
