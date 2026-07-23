"""Support-bundle comparison helpers for governed answers."""

from __future__ import annotations

from typing import Any


def build_comparison_rows(retrieval_result: dict[str, Any], answer: dict[str, Any]) -> list[dict[str, Any]]:
    candidate_by_node = {item.get("candidate_node_id"): item for item in retrieval_result.get("candidates", [])}
    bundle_by_node = {item.get("candidate_node_id"): item for item in retrieval_result.get("support_bundles", [])}
    selected_node_id = (answer.get("selected_model") or {}).get("candidate_node_id")
    rows = []
    for candidate in retrieval_result.get("candidates", []):
        bundle = bundle_by_node.get(candidate.get("candidate_node_id"), {})
        missing_information = bundle.get("missing_information", [])
        rows.append(
            {
                "model_name": candidate.get("candidate_name"),
                "total_retrieval_score": candidate.get("total_score"),
                "recommendation_state": (
                    answer.get("selected_model", {}).get("recommendation_state")
                    if candidate.get("candidate_node_id") == selected_node_id
                    else next(
                        (
                            item.get("recommendation_state")
                            for item in answer.get("alternative_models", [])
                            if item.get("candidate_name") == candidate.get("candidate_name")
                        ),
                        "NO_SELECTION",
                    )
                ),
                "applicability": candidate.get("applicability_classification"),
                "material_match": ", ".join(candidate.get("matched_fields", {}).get("materials", [])) or "No explicit match",
                "missing_inputs": len(missing_information),
                "implementation_availability": bool(bundle.get("implementation_procedure")),
                "verification_status": (candidate.get("verification_summary") or {}).get("overall_status", ""),
                "governance_status": (candidate.get("governance_summary") or {}).get("lifecycle_status", ""),
                "key_limitations": "; ".join(candidate.get("warnings", [])[:2]),
            }
        )
    return rows
