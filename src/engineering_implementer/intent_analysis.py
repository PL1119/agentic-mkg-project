"""Deterministic intent analysis for engineering implementation requests."""

from __future__ import annotations

from .constants import (
    INTENT_APPLICABILITY_ASSESSMENT,
    INTENT_CALCULATION,
    INTENT_EXPLANATION,
    INTENT_IMPLEMENTATION,
    INTENT_MEASUREMENT,
    INTENT_MODEL_COMPARISON,
    INTENT_PREDICTION,
    INTENT_REQUIRED_INPUT_IDENTIFICATION,
    INTENT_SIMULATION,
)
from .output_models import InterpretedIntent


def classify_intent(original_query: str, engineering_query: dict) -> InterpretedIntent:
    text = original_query.strip().lower()
    secondary: list[str] = []
    rationale_parts: list[str] = []

    def has_any(*phrases: str) -> bool:
        return any(phrase in text for phrase in phrases)

    if has_any("measure", "measured", "measurement", "instrument", "sensor", "experimental"):
        primary = INTENT_MEASUREMENT
        rationale_parts.append("The request explicitly asks about measurement.")
    elif has_any("compare", "versus", " vs ", "difference between"):
        primary = INTENT_MODEL_COMPARISON
        rationale_parts.append("The request explicitly compares candidate models.")
    elif has_any("invalid", "unsuitable", "when does", "when is", "not valid", "fail"):
        primary = INTENT_APPLICABILITY_ASSESSMENT
        rationale_parts.append("The request asks about validity or invalidity conditions.")
    elif has_any("input", "inputs", "required input", "missing input", "what is required"):
        primary = INTENT_REQUIRED_INPUT_IDENTIFICATION
        rationale_parts.append("The request asks for required or missing inputs.")
    elif has_any("implement", "implementation", "how would i use", "workflow", "apply this equation"):
        primary = INTENT_IMPLEMENTATION
        rationale_parts.append("The request asks how to implement or apply a model.")
    elif has_any("simulate", "simulation", "solver"):
        primary = INTENT_SIMULATION
        rationale_parts.append("The request asks about simulation behavior.")
    elif has_any("predict", "estimate", "modeled", "modelled", "equation", "what equation"):
        primary = INTENT_PREDICTION
        rationale_parts.append("The request asks for a predictive model or equation.")
    elif has_any("calculate", "calculation", "compute"):
        primary = INTENT_CALCULATION
        rationale_parts.append("The request asks for a calculation-oriented answer.")
    else:
        primary = INTENT_EXPLANATION
        rationale_parts.append("The request is treated as an explanatory engineering question.")

    task_type = engineering_query.get("requested_task_type", "")
    if task_type == "compare_models" and primary != INTENT_MODEL_COMPARISON:
        secondary.append(INTENT_MODEL_COMPARISON)
    if task_type == "identify_missing_inputs" and primary != INTENT_REQUIRED_INPUT_IDENTIFICATION:
        secondary.append(INTENT_REQUIRED_INPUT_IDENTIFICATION)
    if engineering_query.get("implementation_requested") and primary != INTENT_IMPLEMENTATION:
        secondary.append(INTENT_IMPLEMENTATION)

    return InterpretedIntent(
        primary_intent=primary,
        secondary_intents=secondary,
        rationale=" ".join(rationale_parts),
        prediction_requested=primary in {INTENT_PREDICTION, INTENT_CALCULATION, INTENT_SIMULATION},
        measurement_requested=primary == INTENT_MEASUREMENT,
        implementation_requested=primary == INTENT_IMPLEMENTATION or engineering_query.get("implementation_requested", False),
        comparison_requested=primary == INTENT_MODEL_COMPARISON or task_type == "compare_models",
    )
