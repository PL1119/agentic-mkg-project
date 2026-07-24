"""Model-selection logic for the engineering implementer."""

from __future__ import annotations

from typing import Any

from .constants import (
    RECOMMENDATION_ALTERNATIVE,
    RECOMMENDATION_INSUFFICIENT_EVIDENCE,
    RECOMMENDATION_MORE_INFORMATION_REQUIRED,
    RECOMMENDATION_NO_APPROVED_MODEL,
    RECOMMENDATION_NOT_A_MEASUREMENT_METHOD,
    RECOMMENDATION_POTENTIALLY_SUITABLE,
    RECOMMENDATION_SYNTHETIC_EVALUATION_ONLY,
    SYNTHETIC_EXECUTION_MODE,
)


def _candidate_meta(bundle: dict[str, Any], recommendation_state: str, reasons: list[str]) -> dict[str, Any]:
    return {
        "bundle_id": bundle.get("bundle_id"),
        "candidate_record_id": bundle.get("candidate_record_id"),
        "candidate_node_id": bundle.get("candidate_node_id"),
        "candidate_name": bundle.get("candidate_name"),
        "recommendation_state": recommendation_state,
        "reasons": reasons,
    }


def select_models(request, retrieval_result: dict[str, Any], intent: dict[str, Any]) -> dict[str, Any]:
    support_bundles = list(retrieval_result.get("support_bundles", []))
    if retrieval_result.get("eligible_candidate_count", 0) == 0 or not support_bundles:
        return {
            "recommendation_state": RECOMMENDATION_NO_APPROVED_MODEL,
            "selected_bundle": None,
            "selection_reasoning": ["No Controller-approved active engineering model is available in the current governed result set."],
            "alternatives": [],
        }

    selected = support_bundles[0]
    recommendation_state = RECOMMENDATION_POTENTIALLY_SUITABLE
    reasons = ["This bundle is the highest-ranked governed engineering candidate in the retrieval result."]

    if request.execution_mode == SYNTHETIC_EXECUTION_MODE:
        recommendation_state = RECOMMENDATION_SYNTHETIC_EVALUATION_ONLY
        reasons.append("Synthetic evaluation mode is active, so this recommendation is non-production and non-authoritative.")
    elif selected.get("applicability_judgment", {}).get("classification") == "insufficient_information":
        recommendation_state = RECOMMENDATION_MORE_INFORMATION_REQUIRED
        reasons.append("Applicability evidence remains incomplete in the selected support bundle.")

    if intent.get("measurement_requested"):
        procedure = " ".join(
            str(item.get("instruction") or item.get("description") or item.get("label") or "").lower()
            for item in selected.get("implementation_procedure", [])
        )
        if "measure" not in procedure and "sensor" not in procedure and "experiment" not in procedure:
            recommendation_state = RECOMMENDATION_NOT_A_MEASUREMENT_METHOD
            reasons.append("The selected support bundle contains a predictive relation, not a supported measurement procedure.")

    if not selected.get("equation") and not selected.get("implementation_procedure"):
        recommendation_state = RECOMMENDATION_INSUFFICIENT_EVIDENCE
        reasons.append("The selected support bundle lacks an equation and a usable implementation procedure.")

    alternatives = [
        _candidate_meta(
            bundle,
            RECOMMENDATION_ALTERNATIVE if index > 0 else recommendation_state,
            ["Alternate governed candidate retrieved for comparison."],
        )
        for index, bundle in enumerate(support_bundles[: max(request.maximum_models_to_discuss, 1)])
        if index > 0
    ]

    return {
        "recommendation_state": recommendation_state,
        "selected_bundle": selected,
        "selection_reasoning": reasons,
        "alternatives": alternatives,
    }
