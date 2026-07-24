"""Comparison helpers for engineering implementation proposals."""

from __future__ import annotations

from typing import Any


def alternative_models(selection: dict[str, Any], bundle_lookup: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    alternatives: list[dict[str, Any]] = []
    for item in selection.get("alternatives", []):
        bundle = bundle_lookup.get(item.get("bundle_id", ""))
        if not bundle:
            continue
        alternatives.append(
            {
                "bundle_id": bundle.get("bundle_id"),
                "candidate_name": bundle.get("candidate_name"),
                "candidate_record_id": bundle.get("candidate_record_id"),
                "equation": bundle.get("equation"),
                "purpose": bundle.get("purpose"),
                "recommendation_state": item.get("recommendation_state"),
                "reasons": list(item.get("reasons", [])),
            }
        )
    return alternatives
