"""Human Review Workbench helpers for governed engineering candidates."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from src.governed_transparency import load_pending_candidates

from .constants import GRAPH_OUTPUT_ROOT, OUTPUT_ROOT, REQUIRED_CONFIRMATION_TEXT
from .packet_builder import build_human_approval_packet, load_real_candidate_context
from .serialization import load_json_document
from .validation import validate_human_approval_decision
from .workflow import submit_real_human_decision


PENDING_FILTER_ALL = "pending_all"
PENDING_FILTER_APPROVE = "recommended_approve"
PENDING_FILTER_APPROVE_WITH_LIMITATIONS = "recommended_approve_with_limitations"
PENDING_FILTER_REJECT = "recommended_reject"
PENDING_FILTER_REVISION = "recommended_revision"
PENDING_FILTER_INSUFFICIENT_EVIDENCE = "insufficient_evidence"

SORT_MODEL_NAME = "model_name"
SORT_REVIEW_READINESS = "review_readiness"
SORT_BLOCKER_COUNT = "blocker_count"
SORT_SOURCE_PAPER = "source_paper"
SORT_CONTROLLER_RECOMMENDATION = "controller_recommendation"

ALLOWED_HUMAN_DECISIONS = ["APPROVE", "APPROVE_WITH_LIMITATIONS", "REJECT", "REQUEST_REVISION"]


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _string(value: Any) -> str:
    return str(value or "").strip()


def _list_strings(values: list[Any]) -> list[str]:
    result: list[str] = []
    for item in values:
        text = _string(item)
        if text:
            result.append(text)
    return result


def _quantities_with_units(values: list[dict[str, Any]]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for item in values or []:
        unit = item.get("unit")
        if isinstance(unit, dict):
            unit_text = _string(unit.get("unit_text"))
        else:
            unit_text = _string(unit)
        rows.append(
            {
                "name": _string(item.get("name")),
                "symbol": _string(item.get("symbol")),
                "description": _string(item.get("description")),
                "unit": unit_text,
            }
        )
    return rows


def _condition_descriptions(values: list[dict[str, Any]]) -> list[str]:
    rows: list[str] = []
    for item in values or []:
        if isinstance(item, dict):
            text = _string(item.get("description") or item.get("label") or item.get("condition_type"))
            if text:
                rows.append(text)
        else:
            text = _string(item)
            if text:
                rows.append(text)
    return rows


def _evidence_rows(packet: dict[str, Any]) -> list[dict[str, Any]]:
    support_rows = list((packet.get("content_support") or {}).get("rows", []))
    evidence_by_id = {
        _string(item.get("evidence_id")): item
        for item in packet.get("evidence_references", [])
        if isinstance(item, dict) and _string(item.get("evidence_id"))
    }
    rows: list[dict[str, Any]] = []
    for row in support_rows:
        field_path = _string(row.get("field_path"))
        evidence_id = _string(row.get("evidence_id"))
        evidence_ref = evidence_by_id.get(evidence_id, {})
        exact_text = _string(row.get("supporting_text") or evidence_ref.get("evidence_text"))
        support_label = _string(row.get("support_label")).upper() or "UNRESOLVED"
        rows.append(
            {
                "field_path": field_path,
                "support_label": support_label,
                "paper_id": row.get("paper_id") or evidence_ref.get("paper_id"),
                "page": row.get("page") or evidence_ref.get("page"),
                "section_name": row.get("section_name") or evidence_ref.get("section_name"),
                "chunk_id": row.get("chunk_id") or evidence_ref.get("chunk_id"),
                "evidence_id": evidence_id or evidence_ref.get("evidence_id"),
                "exact_text": exact_text if support_label == "DIRECT" else "",
                "paraphrase_text": exact_text if support_label == "PARAPHRASED" else "",
                "inferred_text": exact_text if support_label == "INFERRED" else "",
                "warning": row.get("warning"),
                "rationale": row.get("rationale"),
            }
        )
    return rows


def _review_readiness(entry: dict[str, Any]) -> str:
    if not entry.get("review_packet_available") or not entry.get("decision_template_available"):
        return "insufficient_evidence"
    if entry.get("unresolved_blocker_count", 0) > 0:
        return "ready_for_limited_review"
    return "ready_for_unrestricted_review"


def _review_readiness_rank(value: str) -> int:
    mapping = {
        "ready_for_unrestricted_review": 0,
        "ready_for_limited_review": 1,
        "insufficient_evidence": 2,
    }
    return mapping.get(value, 9)


def _controller_bucket(entry: dict[str, Any]) -> str:
    recommendation = _string(entry.get("controller_recommendation")).upper()
    if recommendation == "RECOMMEND_APPROVE":
        return PENDING_FILTER_APPROVE
    if recommendation == "RECOMMEND_APPROVE_WITH_LIMITATIONS":
        return PENDING_FILTER_APPROVE_WITH_LIMITATIONS
    if recommendation == "RECOMMEND_REJECT":
        return PENDING_FILTER_REJECT
    if recommendation == "RECOMMEND_REVISION":
        return PENDING_FILTER_REVISION
    return PENDING_FILTER_INSUFFICIENT_EVIDENCE


def candidate_accepts_new_human_decision(candidate: dict[str, Any]) -> bool:
    return not bool(candidate.get("approval_decision"))


def _fresh_packet(candidate_id: str, candidate: dict[str, Any]) -> dict[str, Any]:
    try:
        context = load_real_candidate_context(record_id=candidate_id)
    except Exception:
        return candidate.get("approval_packet") or {}
    return build_human_approval_packet(context)


def _queue_entry(candidate: dict[str, Any]) -> dict[str, Any]:
    packet_available = bool(candidate.get("approval_packet"))
    template_available = bool(candidate.get("decision_template_path"))
    phenomenon = _string(candidate.get("predicted_or_modeled_quantity") or candidate.get("physical_meaning") or candidate.get("purpose"))
    entry = {
        "candidate_id": candidate["candidate_id"],
        "model_name": candidate.get("candidate_name") or candidate.get("engineering_model_name") or candidate.get("proposal_title"),
        "modeled_phenomenon": phenomenon,
        "source_paper": candidate.get("paper_title") or candidate.get("paper_id"),
        "paper_id": candidate.get("paper_id"),
        "page": candidate.get("page"),
        "section": candidate.get("section_title") or candidate.get("section_name"),
        "controller_recommendation": candidate.get("controller_recommendation") or candidate.get("controller_decision") or "INSUFFICIENT_EVIDENCE",
        "lifecycle_status": candidate.get("lifecycle_status") or "PENDING",
        "unresolved_blocker_count": len(candidate.get("blocking_issues") or []),
        "evidence_completeness": candidate.get("evidence_completeness") or "unknown",
        "review_packet_available": packet_available,
        "decision_template_available": template_available,
        "review_readiness": "",
        "candidate": candidate,
    }
    entry["review_readiness"] = _review_readiness(entry)
    return entry


def load_review_queue(
    *,
    graph_output_root: Path = GRAPH_OUTPUT_ROOT,
    queue_filter: str = PENDING_FILTER_ALL,
    sort_key: str = SORT_REVIEW_READINESS,
    source_paper: str = "all",
    physical_phenomenon: str = "all",
) -> dict[str, Any]:
    candidates = load_pending_candidates(graph_output_root=graph_output_root, data_mode="REAL")
    queue = [_queue_entry(candidate) for candidate in candidates if candidate.get("approval_packet")]

    if queue_filter != PENDING_FILTER_ALL:
        queue = [item for item in queue if _controller_bucket(item) == queue_filter]
    if source_paper != "all":
        queue = [item for item in queue if _string(item.get("source_paper")) == _string(source_paper)]
    if physical_phenomenon != "all":
        queue = [item for item in queue if _string(item.get("modeled_phenomenon")) == _string(physical_phenomenon)]

    def sort_value(item: dict[str, Any]) -> tuple[Any, ...]:
        if sort_key == SORT_MODEL_NAME:
            return (_string(item.get("model_name")).lower(), _string(item.get("candidate_id")).lower())
        if sort_key == SORT_BLOCKER_COUNT:
            return (int(item.get("unresolved_blocker_count", 0)), _string(item.get("model_name")).lower())
        if sort_key == SORT_SOURCE_PAPER:
            return (_string(item.get("source_paper")).lower(), _string(item.get("model_name")).lower())
        if sort_key == SORT_CONTROLLER_RECOMMENDATION:
            return (_string(item.get("controller_recommendation")).lower(), _string(item.get("model_name")).lower())
        return (_review_readiness_rank(_string(item.get("review_readiness"))), int(item.get("unresolved_blocker_count", 0)), _string(item.get("model_name")).lower())

    queue.sort(key=sort_value)
    return {
        "queue": queue,
        "available_source_papers": sorted({_string(item.get("source_paper")) for item in [_queue_entry(candidate) for candidate in candidates if candidate.get("approval_packet")] if _string(item.get("source_paper"))}),
        "available_phenomena": sorted({_string(item.get("modeled_phenomenon")) for item in [_queue_entry(candidate) for candidate in candidates if candidate.get("approval_packet")] if _string(item.get("modeled_phenomenon"))}),
    }


def build_candidate_detail(candidate_id: str, *, graph_output_root: Path = GRAPH_OUTPUT_ROOT) -> dict[str, Any]:
    candidates = load_pending_candidates(graph_output_root=graph_output_root, data_mode="REAL")
    candidate = next(item for item in candidates if item.get("candidate_id") == candidate_id)
    packet = _fresh_packet(candidate_id, candidate)
    source_reference = ((packet.get("source_references") or [{}])[0] if packet.get("source_references") else {})
    evidence_rows = _evidence_rows(packet)
    direct_rows = [item for item in evidence_rows if item["support_label"] == "DIRECT"]
    paraphrased_rows = [item for item in evidence_rows if item["support_label"] == "PARAPHRASED"]
    inferred_rows = [item for item in evidence_rows if item["support_label"] == "INFERRED"]
    missing_rows = [item for item in evidence_rows if item["support_label"] in {"UNRESOLVED", "UNSUPPORTED"}]
    checklist_lines = [
        "Confirm the equation text matches the cited source exactly.",
        "Confirm every approved field is inside the packet's cited evidence scope.",
        "Do not broaden materials, regimes, units, ranges, or conditions beyond the packet.",
        "Preserve every required warning if any approval is granted.",
        "Do not approve while blocking issues remain unresolved.",
        f"Use the exact confirmation text: {packet.get('required_confirmation_text') or REQUIRED_CONFIRMATION_TEXT}",
    ]
    return {
        "candidate": candidate,
        "identity": {
            "model_name": packet.get("candidate_name") or candidate.get("candidate_name"),
            "record_id": candidate_id,
            "lifecycle_status": candidate.get("lifecycle_status") or "PENDING",
            "controller_recommendation": packet.get("controller_recommendation") or candidate.get("controller_decision"),
        },
        "mathematical_representation": {
            "equation_text": packet.get("equation_text"),
            "normalized_equation": packet.get("normalized_equation"),
            "renderable_latex": packet.get("normalized_equation") or packet.get("equation_text"),
            "variables": _quantities_with_units(packet.get("variables", [])),
            "parameters": _quantities_with_units(packet.get("parameters", [])),
            "outputs": _quantities_with_units(packet.get("outputs", [])),
            "required_inputs": _list_strings(packet.get("required_inputs", [])),
            "expected_units": _list_strings(packet.get("expected_units", [])),
        },
        "scientific_meaning": {
            "physical_phenomenon": packet.get("physical_meaning"),
            "intended_output": packet.get("predicted_or_modeled_quantity"),
            "required_inputs": _list_strings(packet.get("required_inputs", [])),
            "assumptions": _condition_descriptions(packet.get("assumptions", [])),
            "boundary_conditions": _condition_descriptions(packet.get("boundary_conditions", [])),
            "initial_conditions": _condition_descriptions(packet.get("initial_conditions", [])),
            "applicability_conditions": _condition_descriptions(packet.get("operating_conditions", [])),
            "invalidity_conditions": _condition_descriptions(packet.get("invalidity_conditions", [])),
            "material_context": _list_strings(packet.get("applicable_materials", [])),
            "process_context": _list_strings(packet.get("applicable_regimes", [])),
            "limitations": _list_strings(packet.get("limitations", [])),
        },
        "evidence_and_provenance": {
            "paper_id": source_reference.get("paper_id") or candidate.get("paper_id"),
            "paper_title": candidate.get("paper_title"),
            "page": source_reference.get("page") or candidate.get("page"),
            "section": source_reference.get("section_name") or candidate.get("section_name"),
            "chunk_id": source_reference.get("chunk_id") or candidate.get("chunk_id"),
            "source_record_ids": [candidate_id],
            "verifier_findings": _string(((candidate.get("bundle") or {}).get("verification_result") or {}).get("overall_summary")),
            "evidence_strength": candidate.get("evidence_completeness") or "unknown",
            "direct_evidence": direct_rows,
            "paraphrased_evidence": paraphrased_rows,
            "inferred_metadata": inferred_rows,
            "missing_information": missing_rows,
        },
        "review_guidance": {
            "controller_recommendation": packet.get("controller_recommendation"),
            "recommended_use": _list_strings(packet.get("scientifically_defensible_approve_with_limitations_options", [{}])[0].get("approved_limitations", []) if packet.get("scientifically_defensible_approve_with_limitations_options") else []),
            "prohibited_use": [packet.get("numerical_use_warning")] if _string(packet.get("numerical_use_warning")) else [],
            "unresolved_blockers": [item.get("reason") for item in packet.get("blocking_issues", []) if item.get("severity") == "blocking"],
            "missing_information": _list_strings(packet.get("unresolved_fields", [])),
            "suggested_approval_limitations": packet.get("scientifically_defensible_approve_with_limitations_options", []),
            "reviewer_checklist": checklist_lines,
        },
        "packet": packet,
        "template": load_json_document(candidate["decision_template_path"]) if candidate.get("decision_template_path") else None,
    }


def build_human_decision_document(
    packet: dict[str, Any],
    *,
    reviewer_name: str,
    reviewer_role: str,
    review_date: str,
    decision: str,
    rationale: str,
    accepted_limitations: list[str] | None = None,
    requested_revisions: list[str] | None = None,
    comments: str = "",
) -> dict[str, Any]:
    accepted_limitations = _list_strings(accepted_limitations or [])
    requested_revisions = _list_strings(requested_revisions or [])
    approved_fields = []
    if decision in {"APPROVE", "APPROVE_WITH_LIMITATIONS"}:
        approved_fields = ["equation_text", "variables", "parameters", "required_inputs", "outputs"]
    approved_applicability = dict(packet.get("allowed_applicability", {})) if decision in {"APPROVE", "APPROVE_WITH_LIMITATIONS"} else {"materials": [], "regimes": [], "operating_conditions": []}
    blocking_items = _list_strings(packet.get("unresolved_fields", [])) if decision == "APPROVE_WITH_LIMITATIONS" else []
    required_warnings = list(packet.get("required_warning_candidates", [])) if decision in {"APPROVE", "APPROVE_WITH_LIMITATIONS"} else []
    if decision == "APPROVE_WITH_LIMITATIONS":
        for option in packet.get("scientifically_defensible_approve_with_limitations_options", []):
            option_limitations = _list_strings(option.get("approved_limitations", []))
            if option.get("promotion_eligible_now") and set(option_limitations).issubset(set(accepted_limitations)):
                required_warnings = list(dict.fromkeys(required_warnings + _list_strings(option.get("required_warnings", []))))
                break
    return {
        "decision_id": f"human_decision_{_stable_hash([packet['candidate_record_id'], decision, reviewer_name, reviewer_role, review_date, rationale])[:12]}",
        "approval_packet_id": packet["approval_packet_id"],
        "candidate_record_id": packet["candidate_record_id"],
        "decision": decision,
        "reviewer_name": reviewer_name.strip(),
        "reviewer_role": reviewer_role.strip(),
        "decision_timestamp": f"{review_date}T00:00:00Z",
        "rationale": rationale.strip(),
        "approved_fields": approved_fields,
        "excluded_fields": [],
        "approved_applicability": approved_applicability,
        "approved_limitations": accepted_limitations if decision == "APPROVE_WITH_LIMITATIONS" else [],
        "required_warnings": required_warnings,
        "unresolved_nonblocking_items": [],
        "blocking_items": blocking_items,
        "review_date": review_date,
        "explicit_confirmation": REQUIRED_CONFIRMATION_TEXT,
        "packet_signature": packet["packet_signature"],
        "schema_version": packet["schema_version"].replace("packet", "decision"),
        "authoritative": True,
        "requested_revisions": requested_revisions if decision == "REQUEST_REVISION" else [],
        "optional_comments": comments.strip(),
    }


@dataclass(slots=True)
class DecisionPreview:
    decision_document: dict[str, Any]
    validation_errors: list[str]


def preview_human_decision(
    packet: dict[str, Any],
    *,
    reviewer_name: str,
    reviewer_role: str,
    review_date: str,
    decision: str,
    rationale: str,
    accepted_limitations: list[str] | None = None,
    requested_revisions: list[str] | None = None,
    comments: str = "",
    confirmed: bool = False,
) -> DecisionPreview:
    document = build_human_decision_document(
        packet,
        reviewer_name=reviewer_name,
        reviewer_role=reviewer_role,
        review_date=review_date,
        decision=decision,
        rationale=rationale,
        accepted_limitations=accepted_limitations,
        requested_revisions=requested_revisions,
        comments=comments,
    )
    errors = validate_human_approval_decision(document, packet=packet)
    if decision not in ALLOWED_HUMAN_DECISIONS:
        errors.append(f"decision must be one of {ALLOWED_HUMAN_DECISIONS}")
    if not _string(review_date):
        errors.append("review_date is required")
    if not confirmed:
        errors.append("Explicit human confirmation is required before submission")
    return DecisionPreview(decision_document=document, validation_errors=errors)


def submit_review_workbench_decision(
    packet: dict[str, Any],
    *,
    reviewer_name: str,
    reviewer_role: str,
    review_date: str,
    decision: str,
    rationale: str,
    accepted_limitations: list[str] | None = None,
    requested_revisions: list[str] | None = None,
    comments: str = "",
    confirmed: bool,
    output_root: Path = OUTPUT_ROOT,
    graph_output_root: Path = GRAPH_OUTPUT_ROOT,
) -> dict[str, Any]:
    preview = preview_human_decision(
        packet,
        reviewer_name=reviewer_name,
        reviewer_role=reviewer_role,
        review_date=review_date,
        decision=decision,
        rationale=rationale,
        accepted_limitations=accepted_limitations,
        requested_revisions=requested_revisions,
        comments=comments,
        confirmed=confirmed,
    )
    if preview.validation_errors:
        raise ValueError("Invalid review decision:\n- " + "\n- ".join(preview.validation_errors))
    return submit_real_human_decision(
        preview.decision_document,
        output_root=output_root,
        graph_output_root=graph_output_root,
        submission_source="HUMAN_REVIEW_WORKBENCH",
    )
