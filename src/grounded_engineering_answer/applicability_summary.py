"""Applicability summarization for grounded engineering answers."""

from __future__ import annotations


def build_applicability_summary(bundle: dict, selection_state: str) -> dict:
    judgment = dict(bundle.get("applicability_judgment", {}))
    required_inputs = bundle.get("required_inputs", [])
    score_breakdown = bundle.get("score_breakdown", {})
    matched_inputs = set(score_breakdown.get("matched_fields", {}).get("inputs", []))
    missing_information = list(bundle.get("missing_information", []))
    required_input_completeness = {
        "required_count": len(required_inputs),
        "matched_count": sum(
            1
            for item in required_inputs
            if (item.get("label") or item.get("name") or item.get("symbol")) in matched_inputs
        ),
        "status": "complete" if required_inputs and all((item.get("label") or item.get("name") or item.get("symbol")) in matched_inputs for item in required_inputs) else "incomplete",
    }
    return {
        "overall_applicability": judgment.get("classification", "insufficient_information"),
        "material_assessment": {
            "applicable_materials": list(bundle.get("applicable_materials", [])),
            "status": "explicit_compatibility" if bundle.get("applicable_materials") else "insufficient_information",
        },
        "regime_assessment": {
            "applicable_regimes": list(bundle.get("applicable_regimes", [])),
            "status": "explicit_compatibility" if bundle.get("applicable_regimes") else "insufficient_information",
        },
        "operating_condition_assessment": {
            "validity_ranges": list(bundle.get("validity_ranges", [])),
            "status": "explicit_compatibility" if bundle.get("validity_ranges") else "insufficient_information",
        },
        "assumption_assessment": {"assumptions": list(bundle.get("assumptions", []))},
        "initial_condition_assessment": {"initial_conditions": list(bundle.get("initial_conditions", []))},
        "boundary_condition_assessment": {"boundary_conditions": list(bundle.get("boundary_conditions", []))},
        "validity_range_assessment": {"validity_conditions": list(bundle.get("validity_conditions", []))},
        "invalidity_assessment": {"invalidity_conditions": list(bundle.get("invalidity_conditions", []))},
        "calibration_assessment": {"calibration_requirements": list(bundle.get("calibration_requirements", []))},
        "required_input_completeness": required_input_completeness,
        "supporting_evidence": list(bundle.get("evidence", [])),
        "missing_information": missing_information,
        "disqualifying_conditions": list(judgment.get("disqualifying_conditions", [])),
        "warnings": list(bundle.get("warnings", [])),
        "recommendation_state": selection_state,
    }
