"""Missing-information analysis for engineering implementation proposals."""

from __future__ import annotations

from typing import Any


def known_input_records(engineering_query: dict[str, Any]) -> list[dict[str, Any]]:
    known: list[dict[str, Any]] = []
    for item in engineering_query.get("known_inputs", []):
        known.append({"kind": "known_input", "value": item})
    for item in engineering_query.get("known_materials", []):
        known.append({"kind": "known_material", "value": item})
    for item in engineering_query.get("known_operating_conditions", []):
        known.append({"kind": "known_operating_condition", "value": item})
    for item in engineering_query.get("known_regimes", []):
        known.append({"kind": "known_regime", "value": item})
    return known


def identify_missing_required_inputs(engineering_query: dict[str, Any], bundle: dict[str, Any]) -> list[dict[str, Any]]:
    known_inputs = {str(item).strip().lower() for item in engineering_query.get("known_inputs", [])}
    missing: list[dict[str, Any]] = []
    for item in bundle.get("required_inputs", []):
        label = (item.get("label") or item.get("name") or item.get("symbol") or "").strip()
        normalized = label.lower()
        if not label:
            continue
        if normalized not in known_inputs:
            missing.append(
                {
                    "label": label,
                    "symbol": item.get("symbol"),
                    "reason_required": item.get("description") or item.get("role") or "Required by the selected governing relation.",
                    "supported_unit": item.get("unit"),
                    "support_annotation": item.get("support_annotation"),
                }
            )
    return missing
