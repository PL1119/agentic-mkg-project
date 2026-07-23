"""Answer-section helpers for governed engineering rendering."""

from __future__ import annotations

from typing import Any


def _append_section(sections: list[dict[str, Any]], title: str, value: Any) -> None:
    if value in (None, "", [], {}):
        return
    sections.append({"title": title, "value": value})


def build_missing_information_rows(answer: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    for item in answer.get("missing_information", []):
        rows.append(
            {
                "name": item.get("name"),
                "reason_required": item.get("reason_required"),
                "blocks_use": item.get("blocks_use", False),
                "user_can_provide": item.get("user_can_provide", False),
                "follow_up_question": item.get("suggested_follow_up_question", ""),
            }
        )
    return rows


def build_answer_sections(answer: dict[str, Any]) -> list[dict[str, Any]]:
    sections: list[dict[str, Any]] = []
    _append_section(sections, "Answer summary", answer.get("answer_summary"))
    _append_section(sections, "Recommended model", answer.get("selected_model"))
    _append_section(sections, "Equation", answer.get("equation"))
    _append_section(sections, "What it predicts", answer.get("what_it_predicts"))
    _append_section(sections, "Why it is relevant", answer.get("why_it_is_relevant"))
    _append_section(sections, "Applicability", answer.get("applicability_summary"))
    _append_section(sections, "Required inputs", answer.get("required_inputs"))
    _append_section(sections, "Known inputs", answer.get("known_inputs"))
    _append_section(sections, "Missing information", answer.get("missing_information"))
    _append_section(sections, "Implementation guidance", answer.get("implementation_plan"))
    _append_section(sections, "Assumptions", answer.get("assumptions"))
    _append_section(sections, "Initial conditions", answer.get("initial_conditions"))
    _append_section(sections, "Boundary conditions", answer.get("boundary_conditions"))
    _append_section(sections, "Validity conditions", answer.get("validity_conditions"))
    _append_section(sections, "Invalidity conditions", answer.get("invalidity_conditions"))
    _append_section(sections, "Numerical cautions", answer.get("numerical_considerations"))
    _append_section(sections, "Alternatives", answer.get("alternative_models"))
    _append_section(sections, "Limitations", answer.get("limitations"))
    _append_section(sections, "Evidence and provenance", answer.get("evidence"))
    _append_section(sections, "Verification status", answer.get("verification_summary"))
    _append_section(sections, "Governance status", answer.get("governance_summary"))
    _append_section(sections, "Traceability", answer.get("traceability"))
    return sections
