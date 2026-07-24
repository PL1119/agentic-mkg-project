"""Form-state helpers for governed engineering queries."""

from __future__ import annotations


GOVERNED_TASK_TYPES = {
    "general_engineering_answer": "Engineering answer",
    "equation_explanation": "Equation explanation",
    "applicability_assessment": "Applicability assessment",
    "implementation_guidance": "Implementation guidance",
    "missing_input_analysis": "Missing-input analysis",
    "model_comparison": "Model comparison",
}

DEFAULT_GOVERNED_FORM_STATE = {
    "question": "",
    "material": "",
    "operating_condition": "",
    "known_inputs_text": "",
    "task_type": "general_engineering_answer",
    "implementation_requested": False,
    "comparison_requested": False,
    "maximum_models": 2,
    "show_pending_knowledge": True,
    "maximum_pending_candidates": 3,
    "pending_status_filter": "all",
}


def normalize_known_inputs(text: str) -> list[str]:
    if not text.strip():
        return []
    parts = []
    for line in text.replace(";", ",").split(","):
        value = line.strip()
        if value and value not in parts:
            parts.append(value)
    return parts


def build_governed_form_state(**overrides) -> dict[str, object]:
    state = dict(DEFAULT_GOVERNED_FORM_STATE)
    state.update(overrides)
    state["known_inputs"] = normalize_known_inputs(str(state.get("known_inputs_text", "")))
    return state
