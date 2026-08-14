"""Deterministic follow-up suggestion helpers."""

from __future__ import annotations


def build_follow_up_suggestions(answer: dict, retrieval_result: dict) -> list[str]:
    suggestions: list[str] = []
    outcome = str(answer.get("outcome", ""))
    has_equation = bool(answer.get("equation"))
    has_evidence = bool(answer.get("evidence"))
    has_missing = bool(answer.get("missing_information"))
    multiple_models = len(retrieval_result.get("support_bundles", [])) > 1
    has_pending = bool(retrieval_result.get("pending_matches"))

    if has_missing:
        suggestions.append("What inputs are required?")
        suggestions.append("What information is still missing?")
    if has_equation:
        suggestions.append("What assumptions does this model make?")
        suggestions.append("When should this equation not be used?")
    if has_evidence:
        suggestions.append("Show the source evidence.")
    if multiple_models:
        suggestions.append("Compare available models.")
    if outcome == "NO_APPROVED_KNOWLEDGE" and has_pending:
        suggestions.append("What evidence is still missing?")
    if answer.get("implementation_plan"):
        suggestions.append("Create an implementation plan.")

    if not suggestions:
        suggestions = [
            "What inputs are required?",
            "Show the source evidence.",
            "What assumptions does this model make?",
        ]

    unique: list[str] = []
    for item in suggestions:
        if item not in unique:
            unique.append(item)
    return unique[:5]
