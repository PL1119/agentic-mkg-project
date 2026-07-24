"""Revision-request construction for Phase 3C2."""

from __future__ import annotations

from src.engineering_knowledge import model_to_dict

from .output_models import EngineeringImplementationRevisionRequest, generate_revision_request_id


def build_revision_request(result: dict) -> dict:
    blocking_issues = list(result.get("blocking_issues", []))
    fields_requiring_revision: list[str] = []
    evidence_required: list[str] = []
    user_information_required: list[str] = []
    for issue in blocking_issues:
        category = issue.get("category", "")
        if category and category not in fields_requiring_revision:
            fields_requiring_revision.append(category)
        text = issue.get("text", "")
        if "evidence" in text.lower():
            evidence_required.append(text)
        if "input" in text.lower() or "material" in text.lower() or "condition" in text.lower():
            user_information_required.append(text)
    revision = EngineeringImplementationRevisionRequest(
        revision_request_id=generate_revision_request_id(result.get("verification_result_id", "")),
        source_verification_result_id=result.get("verification_result_id", ""),
        source_implementation_proposal_id=result.get("implementation_proposal_id", ""),
        blocking_issues=blocking_issues,
        fields_requiring_revision=fields_requiring_revision,
        evidence_required=evidence_required,
        user_information_required=user_information_required,
        suggested_follow_up_questions=list(result.get("required_user_follow_up", [])),
        prohibited_unsupported_changes=[
            "Do not silently alter the equation text.",
            "Do not invent units, constants, validity ranges, or measurement procedures.",
            "Do not strengthen suitability claims beyond the governed evidence.",
        ],
        verifier_rationale=list(result.get("requested_revisions", [])),
        authoritative=False,
    )
    return model_to_dict(revision)
