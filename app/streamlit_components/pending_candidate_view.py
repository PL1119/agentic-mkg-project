"""Pending-candidate view helpers for Phase 3C4 Streamlit rendering."""

from __future__ import annotations

from typing import Any


NOT_AVAILABLE = "Not available"


def _list_if_present(value: Any) -> list[Any]:
    if not value:
        return []
    if isinstance(value, list):
        return value
    return [value]


def _display_text(value: Any) -> str:
    if value is None:
        return NOT_AVAILABLE
    text = str(value).strip()
    return text or NOT_AVAILABLE


def _extract_named_items(values: Any) -> list[str]:
    items = _list_if_present(values)
    result: list[str] = []
    for item in items:
        if isinstance(item, dict):
            label = item.get("name") or item.get("label") or item.get("description") or item.get("reason")
            if label:
                result.append(str(label))
        elif item:
            result.append(str(item))
    return result


def _format_review_status(candidate: dict[str, Any]) -> str:
    approval_status = str(candidate.get("approval_status") or "").lower()
    lifecycle_status = str(candidate.get("lifecycle_status") or "").upper()
    controller_decision = str(candidate.get("controller_decision") or "").upper()
    repair_status = str(candidate.get("repair_status") or "").upper()
    readiness = str(candidate.get("readiness_assessment") or "").upper()
    if approval_status in {"awaiting_human_approval", "approved_human_decision_recorded", "rejected_by_human_reviewer", "revision_requested_by_human_reviewer"}:
        if approval_status == "awaiting_human_approval":
            return "Awaiting Human Approval"
        if approval_status == "approved_human_decision_recorded":
            return "Approved"
        if approval_status == "rejected_by_human_reviewer":
            return "Rejected"
        if approval_status == "revision_requested_by_human_reviewer":
            return "Revision Required"
    if approval_status.startswith("approval_packet_generated"):
        return "Awaiting Human Approval"
    if "REQUEST_REVISION" in {lifecycle_status, controller_decision, repair_status}:
        return "Revision Required"
    if (
        "HOLD_FOR_MORE_EVIDENCE" in {lifecycle_status, controller_decision}
        or "MORE_EVIDENCE_REQUIRED" == readiness
    ):
        return "Awaiting Evidence"
    return "Pending Review"


def _reason_not_approved(candidate: dict[str, Any]) -> str:
    if candidate.get("blocking_issues"):
        return str(candidate["blocking_issues"][0])
    if candidate.get("missing_information"):
        return f"Missing information: {candidate['missing_information'][0]}"
    if candidate.get("controller_reasoning"):
        return str(candidate["controller_reasoning"])
    if candidate.get("requested_revisions"):
        return f"Requested revision: {candidate['requested_revisions'][0]}"
    if str(candidate.get("approval_status") or "") in {"awaiting_human_approval", "approved_human_decision_recorded", "rejected_by_human_reviewer", "revision_requested_by_human_reviewer"}:
        status = str(candidate.get("approval_status") or "")
        if status == "awaiting_human_approval":
            return "Explicit human approval has not been completed."
        if status == "rejected_by_human_reviewer":
            return "A human reviewer rejected this candidate for governed promotion."
        if status == "revision_requested_by_human_reviewer":
            return "A human reviewer requested revision before any governed promotion."
    if str(candidate.get("approval_status") or "").startswith("approval_packet_generated"):
        return "Explicit human approval has not been completed."
    return "Additional scientific review is still required before governed promotion."


def _completeness_text(value: Any) -> str:
    if not value:
        return NOT_AVAILABLE
    normalized = str(value).replace("_", " ").strip()
    return normalized.capitalize() if normalized else NOT_AVAILABLE


def _proposal_title(candidate: dict[str, Any]) -> str:
    for value in [
        candidate.get("proposal_title"),
        candidate.get("candidate_name"),
        candidate.get("engineering_model_name"),
        candidate.get("purpose"),
        candidate.get("physical_meaning"),
    ]:
        text = str(value or "").strip()
        if text and not text.startswith("ekr_"):
            return text
    return "Pending engineering candidate"


def build_pending_candidate_summary(
    *,
    total_candidates: int,
    shown_candidates: int,
    approved_count: int,
) -> list[str]:
    summary = ["No controller-approved engineering models currently exist."]
    candidate_noun = "candidate" if total_candidates == 1 else "candidates"
    if total_candidates > 0:
        summary.append(
            f"However, {total_candidates} engineering {candidate_noun} have been extracted from the literature and are awaiting scientific review."
        )
    if shown_candidates and shown_candidates != total_candidates:
        summary.append(f"Showing {shown_candidates} query-relevant pending candidates below.")
    summary.append(
        "The information below is informational only and has NOT been promoted into the governed knowledge graph."
    )
    return summary


def build_pending_candidate_card(candidate: dict[str, Any], *, ordinal: int) -> dict[str, Any]:
    known_inputs = _extract_named_items(candidate.get("inputs"))
    predicted_outputs = _extract_named_items(candidate.get("outputs"))
    implementation_notes = _extract_named_items(candidate.get("implementation_notes"))
    developer_details = [
        ("Candidate ID", candidate.get("candidate_id")),
        ("Chunk ID", candidate.get("chunk_id")),
        ("Graph ID", candidate.get("candidate_id")),
        ("Reviewed proposal ID", ((candidate.get("bundle") or {}).get("reviewed_proposal_id"))),
        ("Verification result ID", ((candidate.get("bundle") or {}).get("verification_result_id"))),
        ("Controller decision ID", ((candidate.get("bundle") or {}).get("controller_decision_id"))),
        ("Approval packet ID", ((candidate.get("approval_packet") or {}).get("approval_packet_id"))),
        ("Packet signature", ((candidate.get("approval_packet") or {}).get("packet_signature"))),
    ]
    return {
        "heading": f"Pending Candidate #{ordinal}",
        "proposal_title": _proposal_title(candidate),
        "engineering_model_name": _display_text(candidate.get("engineering_model_name") or candidate.get("candidate_name")),
        "equation_label": _display_text(candidate.get("equation_number") or candidate.get("equation_name")),
        "paper_title": _display_text(candidate.get("paper_title")),
        "section_title": _display_text(candidate.get("section_title")),
        "page_label": _display_text(candidate.get("page")),
        "review_status": _format_review_status(candidate),
        "reason_not_approved": _reason_not_approved(candidate),
        "known_inputs": known_inputs or [NOT_AVAILABLE],
        "predicted_outputs": predicted_outputs or [NOT_AVAILABLE],
        "implementation_notes": implementation_notes or [NOT_AVAILABLE],
        "supporting_evidence_count": len(candidate.get("evidence_ids") or candidate.get("evidence_excerpts") or []),
        "provenance_completeness": _completeness_text(candidate.get("provenance_completeness")),
        "evidence_completeness": _completeness_text(candidate.get("evidence_completeness")),
        "developer_details": [(label, _display_text(value)) for label, value in developer_details],
    }


def build_pending_candidate_sections(candidate: dict[str, Any]) -> list[dict[str, Any]]:
    sections: list[dict[str, Any]] = [
        {"title": "Status", "value": _list_if_present(candidate.get("labels")) + [item for item in [candidate.get("lifecycle_status")] if item]},
        {"title": "Source", "value": [item for item in [candidate.get("paper_title"), candidate.get("page"), candidate.get("section_title")] if item is not None]},
        {"title": "Potential suitability", "value": candidate.get("suitability_assessment")},
        {"title": "Readiness", "value": candidate.get("readiness_assessment")},
        {"title": "Purpose", "value": candidate.get("purpose")},
        {"title": "Physical meaning", "value": candidate.get("physical_meaning")},
        {"title": "Inputs", "value": _list_if_present(candidate.get("inputs"))},
        {"title": "Outputs", "value": _list_if_present(candidate.get("outputs"))},
        {"title": "Variables", "value": _list_if_present(candidate.get("variables"))},
        {"title": "Parameters", "value": _list_if_present(candidate.get("parameters"))},
        {"title": "Assumptions", "value": _list_if_present(candidate.get("assumptions"))},
        {"title": "Material applicability", "value": _list_if_present(candidate.get("material_applicability"))},
        {"title": "Operating regimes", "value": _list_if_present(candidate.get("operating_regimes"))},
        {"title": "Evidence", "value": _list_if_present(candidate.get("evidence_excerpts"))},
        {"title": "Missing information", "value": _list_if_present(candidate.get("missing_information"))},
        {"title": "Blocking issues", "value": _list_if_present(candidate.get("blocking_issues"))},
        {"title": "Limitations", "value": _list_if_present(candidate.get("limitations"))},
        {"title": "Warnings", "value": _list_if_present(candidate.get("warnings"))},
        {"title": "Requested revisions", "value": _list_if_present(candidate.get("requested_revisions"))},
        {"title": "Suggested next steps", "value": _list_if_present(candidate.get("recommended_next_steps"))},
    ]
    return [section for section in sections if section["value"]]
