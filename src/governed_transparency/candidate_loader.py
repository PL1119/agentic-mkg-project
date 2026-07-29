"""Load and normalize real pending candidates for Phase 3C4 transparency."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.engineering_knowledge.serialization import load_json_file
from src.engineering_knowledge_graph.serialization import load_current_engineering_graph
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles

from .candidate_trace import build_workflow_trace


PROJECT_ROOT = Path(__file__).resolve().parents[2]
APPROVAL_REAL_PACKET_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_approval" / "real_review" / "packets"
APPROVAL_REAL_TEMPLATE_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_approval" / "real_review" / "decision_templates"
APPROVAL_REAL_DECISION_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_approval" / "real_review" / "decisions"
REPAIR_PACKET_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_repair" / "review_packets"
REPAIR_RECORD_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_repair" / "repaired_records"
REPAIR_READINESS_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_repair" / "readiness"
PROMOTION_AUDIT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_promotion" / "audits"
PROMOTION_DECISION_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_promotion" / "candidate_decisions"
IMPLEMENTATION_VERIFIER_REAL_ROOT = PROJECT_ROOT / "outputs" / "engineering_implementation_verifier" / "real_evaluation" / "verification_results"


def _title_from_source_file(source_file: str | None) -> str | None:
    if not source_file:
        return None
    stem = Path(str(source_file)).stem
    parts = [part for part in stem.split("_") if part and not part.startswith("paper")]
    if not parts:
        parts = [stem]
    normalized = []
    acronym_map = {"lpbf": "LPBF", "sph": "SPH", "cha": "CHA"}
    for part in parts:
        lowered = part.lower()
        normalized.append(acronym_map.get(lowered, part.capitalize()))
    return " ".join(normalized).strip() or None


def _list_json(root: Path) -> dict[str, dict[str, Any]]:
    if not root.exists():
        return {}
    result = {}
    for path in sorted(root.glob("*.json")):
        result[path.stem] = load_json_file(path)
    return result


def _approval_packet_index() -> tuple[dict[str, dict[str, Any]], dict[str, Path]]:
    packets: dict[str, dict[str, Any]] = {}
    paths: dict[str, Path] = {}
    if not APPROVAL_REAL_PACKET_ROOT.exists():
        return packets, paths
    for path in sorted(APPROVAL_REAL_PACKET_ROOT.glob("*.json")):
        payload = load_json_file(path)
        if payload.get("data_mode") != "REAL":
            continue
        record_id = payload.get("candidate_record_id")
        if not record_id:
            continue
        packets[record_id] = payload
        paths[record_id] = path
    return packets, paths


def _approval_decision_index() -> tuple[dict[str, dict[str, Any]], dict[str, Path]]:
    decisions: dict[str, dict[str, Any]] = {}
    paths: dict[str, Path] = {}
    if not APPROVAL_REAL_DECISION_ROOT.exists():
        return decisions, paths
    for path in sorted(APPROVAL_REAL_DECISION_ROOT.glob("*_decision.json")):
        payload = load_json_file(path)
        record_id = payload.get("candidate_record_id")
        if not record_id:
            continue
        decisions[record_id] = payload
        paths[record_id] = path
    return decisions, paths


def _repair_review_index() -> tuple[dict[str, dict[str, Any]], dict[str, Path]]:
    packets: dict[str, dict[str, Any]] = {}
    paths: dict[str, Path] = {}
    if not REPAIR_PACKET_ROOT.exists():
        return packets, paths
    for path in sorted(REPAIR_PACKET_ROOT.glob("*.json")):
        payload = load_json_file(path)
        record_id = payload.get("candidate_record_id") or (payload.get("packet", {}) or {}).get("candidate_record_id")
        if not record_id:
            continue
        packets[record_id] = payload
        paths[record_id] = path
    return packets, paths


def _record_index(root: Path, key: str) -> tuple[dict[str, dict[str, Any]], dict[str, Path]]:
    result: dict[str, dict[str, Any]] = {}
    paths: dict[str, Path] = {}
    if not root.exists():
        return result, paths
    for path in sorted(root.glob("*.json")):
        payload = load_json_file(path)
        record_id = payload.get(key) or (payload.get("current_record", {}) or {}).get("record_id")
        if not record_id:
            record_id = path.stem
        result[record_id] = payload
        paths[record_id] = path
    return result, paths


def _promotion_indexes() -> tuple[dict[str, dict[str, Any]], dict[str, Path], dict[str, dict[str, Any]], dict[str, Path]]:
    audits_by_record: dict[str, dict[str, Any]] = {}
    audit_paths: dict[str, Path] = {}
    if PROMOTION_AUDIT_ROOT.exists():
        for path in sorted(PROMOTION_AUDIT_ROOT.glob("*.json")):
            payload = load_json_file(path)
            record_id = payload.get("record_id")
            if record_id:
                audits_by_record[record_id] = payload
                audit_paths[record_id] = path
    decisions_by_record: dict[str, dict[str, Any]] = {}
    decision_paths: dict[str, Path] = {}
    if PROMOTION_DECISION_ROOT.exists():
        for path in sorted(PROMOTION_DECISION_ROOT.glob("*.json")):
            payload = load_json_file(path)
            record_id = payload.get("record_id")
            if record_id:
                decisions_by_record[record_id] = payload
                decision_paths[record_id] = path
    return audits_by_record, audit_paths, decisions_by_record, decision_paths


def _implementation_verifier_lookup(record_id: str, approval_packet: dict[str, Any] | None) -> tuple[dict[str, Any] | None, Path | None]:
    if not approval_packet:
        return None, None
    reference = approval_packet.get("implementation_verification_reference")
    if not reference:
        return None, None
    result_id = reference.get("verification_result_id")
    if not result_id:
        return reference, None
    for path in IMPLEMENTATION_VERIFIER_REAL_ROOT.glob("*.json"):
        payload = load_json_file(path)
        if payload.get("verification_result_id") == result_id:
            return payload, path
    return reference, None


def _string_list(values: list[Any]) -> list[str]:
    result: list[str] = []
    for item in values:
        if isinstance(item, dict):
            label = item.get("label") or item.get("name") or item.get("description") or item.get("reason")
            if label:
                result.append(str(label))
        elif item:
            result.append(str(item))
    return result


def _extract_base_fields(primary: dict[str, Any], repaired_record: dict[str, Any] | None, bundle: dict[str, Any] | None, pending_item: dict[str, Any]) -> dict[str, Any]:
    record = ((repaired_record or {}).get("current_record") or (bundle or {}).get("record") or {})
    source_ref = ((primary.get("source_references") or [{}])[0] if primary.get("source_references") else {})
    provenance = pending_item.get("source_provenance", {})
    builder_packet = (bundle or {}).get("builder_packet", {})
    source_file = (
        source_ref.get("source_file")
        or primary.get("source_file")
        or record.get("provenance", {}).get("source_file")
        or provenance.get("source_file")
    )
    proposal_title = (
        primary.get("proposal_title")
        or primary.get("candidate_name")
        or primary.get("equation_or_model_name")
        or builder_packet.get("equation_name")
        or record.get("name")
    )
    engineering_model_name = (
        primary.get("equation_or_model_name")
        or primary.get("candidate_name")
        or builder_packet.get("equation_name")
        or record.get("name")
    )
    equation_name = builder_packet.get("equation_name") or record.get("name") or primary.get("candidate_name")
    return {
        "proposal_title": proposal_title,
        "candidate_name": primary.get("candidate_name") or primary.get("equation_or_model_name") or record.get("name") or (bundle or {}).get("record", {}).get("name") or pending_item.get("source_record_id"),
        "engineering_model_name": engineering_model_name,
        "equation_name": equation_name,
        "equation_number": source_ref.get("equation_number") or primary.get("equation_number") or record.get("equation_number"),
        "equation_or_model_text": primary.get("equation_text") or primary.get("equation_or_model") or primary.get("equation_or_model_text") or record.get("original_equation") or record.get("normalized_equation"),
        "paper_title": source_ref.get("paper_title") or primary.get("paper_title") or record.get("provenance", {}).get("paper_title") or provenance.get("paper_title") or _title_from_source_file(source_file),
        "paper_id": source_ref.get("paper_id") or primary.get("paper_id") or record.get("provenance", {}).get("paper_id") or provenance.get("paper_id"),
        "page": source_ref.get("page") if source_ref.get("page") is not None else primary.get("page", record.get("provenance", {}).get("page", provenance.get("page"))),
        "section_id": source_ref.get("section_id") or record.get("provenance", {}).get("section_id") or provenance.get("section_id"),
        "section_name": source_ref.get("section_name") or primary.get("section_name") or record.get("provenance", {}).get("section_name") or provenance.get("section_name"),
        "section_title": source_ref.get("section_name") or primary.get("section_name") or record.get("provenance", {}).get("section_name") or provenance.get("section_name"),
        "chunk_id": source_ref.get("chunk_id") or primary.get("chunk_id") or record.get("provenance", {}).get("chunk_id") or provenance.get("chunk_id"),
        "source_file": source_file,
        "purpose": primary.get("intended_engineering_purpose") or primary.get("purpose") or record.get("purpose"),
        "physical_meaning": primary.get("physical_meaning") or record.get("physical_meaning"),
        "inputs": primary.get("required_inputs") or _string_list(record.get("inputs", [])) or [],
        "outputs": primary.get("outputs") or record.get("outputs", []),
        "variables": primary.get("variables") or record.get("variables", []),
        "parameters": primary.get("parameters") or record.get("parameters", []),
        "assumptions": primary.get("assumptions") or record.get("assumptions", []),
        "material_applicability": primary.get("applicable_materials") or record.get("applicable_materials", []),
        "operating_regimes": primary.get("applicable_regimes") or record.get("applicable_regimes", []),
        "limitations": primary.get("limitations") or record.get("limitations", []),
        "warnings": primary.get("required_warning_candidates") or [],
        "implementation_notes": primary.get("implementation_notes") or primary.get("implementation_procedure") or record.get("implementation_procedure") or record.get("notes"),
    }


def load_pending_candidates(*, graph_output_root: Path, data_mode: str = "REAL") -> list[dict[str, Any]]:
    if data_mode != "REAL":
        return []
    graph_view = load_current_engineering_graph(output_root=graph_output_root)
    pending_items = {item.get("source_record_id"): item for item in graph_view.list_pending_items() if item.get("source_record_id")}
    bundles = {item["record_id"]: item for item in load_real_proposal_bundles(graph_output_root=graph_output_root)}
    approval_packets, approval_packet_paths = _approval_packet_index()
    approval_decisions, approval_decision_paths = _approval_decision_index()
    repair_packets, repair_packet_paths = _repair_review_index()
    repaired_records, repaired_record_paths = _record_index(REPAIR_RECORD_ROOT, "record_id")
    repair_readiness, repair_readiness_paths = _record_index(REPAIR_READINESS_ROOT, "record_id")
    promotion_audits, promotion_audit_paths, promotion_decisions, promotion_decision_paths = _promotion_indexes()
    templates, template_paths = _record_index(APPROVAL_REAL_TEMPLATE_ROOT, "candidate_record_id")

    record_ids = sorted(set(pending_items) | set(approval_packets) | set(repair_packets) | set(promotion_audits))
    candidates: list[dict[str, Any]] = []
    for record_id in record_ids:
        pending_item = pending_items.get(record_id, {})
        bundle = bundles.get(record_id)
        approval_packet = approval_packets.get(record_id)
        approval_decision = approval_decisions.get(record_id)
        repair_packet = repair_packets.get(record_id)
        repaired_record = repaired_records.get(record_id)
        readiness = repair_readiness.get(record_id)
        promotion_audit = promotion_audits.get(record_id)
        candidate_decision = promotion_decisions.get(record_id)
        implementation_verifier_reference, implementation_verifier_path = _implementation_verifier_lookup(record_id, approval_packet)

        if approval_packet:
            primary = approval_packet
            source_level = "phase3c3_approval_packet"
        elif repair_packet:
            primary = repair_packet.get("packet", {})
            source_level = "phase3b5_repair_review_packet"
        elif promotion_audit:
            primary = promotion_audit
            source_level = "phase3b4_promotion_audit"
        else:
            primary = pending_item
            source_level = "phase3a5_pending_item"

        base = _extract_base_fields(primary, repaired_record, bundle, pending_item)
        evidence_refs = approval_packet.get("evidence_references", []) if approval_packet else (primary.get("evidence_table") or [])
        evidence_ids = [
            item.get("evidence_id")
            for item in (approval_packet.get("evidence_references", []) if approval_packet else ((promotion_audit or {}).get("evidence_coverage", {}) or {}).get("evidence_ids", []))
            if isinstance(item, dict) and item.get("evidence_id")
        ]
        if not evidence_ids and promotion_audit:
            evidence_ids = list((promotion_audit.get("evidence_coverage", {}) or {}).get("evidence_ids", []))
        missing_information = []
        blocking_issues = []
        if approval_packet:
            missing_information.extend(list(approval_packet.get("unresolved_fields", [])))
            blocking_issues.extend([item.get("reason") for item in approval_packet.get("blocking_issues", []) if item.get("severity") == "blocking"])
        if candidate_decision:
            missing_information.extend([item.get("detail") for item in candidate_decision.get("non_blocking_limitations", []) if item.get("detail")])
            blocking_issues.extend([item.get("detail") for item in candidate_decision.get("blocking_gaps", []) if item.get("detail")])
        requested_revisions = list(dict.fromkeys(
            list((pending_item or {}).get("requested_revisions", []))
            + list((promotion_audit or {}).get("controller_requested_revisions", []))
            + list((implementation_verifier_reference or {}).get("requested_revisions", []))
        ))
        next_steps = []
        for gap in list(approval_packet.get("unresolved_fields", []) if approval_packet else []) + list((repair_packet.get("packet", {}) or {}).get("blocking_gaps", []) if repair_packet else []):
            mapping = {
                "units": "Define explicit units from the cited source before approval.",
                "validity_ranges": "Establish explicit validity bounds from the cited source before approval.",
                "full validity_ranges": "Establish explicit validity bounds from the cited source before approval.",
                "invalidity_conditions": "Document unsupported regimes or invalidity conditions from the cited source.",
                "boundary_conditions": "Provide boundary conditions from the cited source or supporting real artifact.",
                "initial_conditions": "Provide initial conditions from the cited source or supporting real artifact.",
                "variables": "Verify missing variable definitions before approval.",
                "explicit coefficient units": "Verify coefficient units before approval.",
            }
            if gap in mapping:
                next_steps.append(mapping[gap])
        next_steps.extend(requested_revisions)
        if approval_packet or repair_packet:
            next_steps.append("Complete explicit human review before any governed approval can occur.")
        source_artifacts = [str(path) for path in [
            approval_packet_paths.get(record_id),
            approval_decision_paths.get(record_id),
            repair_packet_paths.get(record_id),
            repaired_record_paths.get(record_id),
            repair_readiness_paths.get(record_id),
            promotion_audit_paths.get(record_id),
            promotion_decision_paths.get(record_id),
            template_paths.get(record_id),
            implementation_verifier_path,
        ] if path]
        decision_value = str((approval_decision or {}).get("decision", "")).upper()
        if decision_value in {"APPROVE", "APPROVE_WITH_LIMITATIONS"}:
            approval_status = "approved_human_decision_recorded"
        elif decision_value == "REJECT":
            approval_status = "rejected_by_human_reviewer"
        elif decision_value == "REQUEST_REVISION":
            approval_status = "revision_requested_by_human_reviewer"
        elif approval_packet:
            approval_status = "awaiting_human_approval"
        else:
            approval_status = "no_human_approval_packet"
        if decision_value in {"APPROVE", "APPROVE_WITH_LIMITATIONS"}:
            lifecycle_status = "APPROVED"
        elif decision_value == "REJECT":
            lifecycle_status = "REJECTED"
        elif decision_value == "REQUEST_REVISION":
            lifecycle_status = "REVISION_REQUESTED"
        else:
            lifecycle_status = pending_item.get("decision_action") or (candidate_decision or {}).get("recommended_action") or (repair_packet.get("packet", {}) or {}).get("repair_status")
        candidate = {
            "candidate_id": record_id,
            "source_hierarchy_level": source_level,
            "source_artifacts": source_artifacts,
            "authoritative": False,
            "labels": ["Pending", "Not approved", "Informational only", "Human review required"],
            "lifecycle_status": lifecycle_status,
            "controller_decision": pending_item.get("decision_action") or (bundle or {}).get("controller_decision", {}).get("action"),
            "controller_reasoning": pending_item.get("reason") or (bundle or {}).get("controller_decision", {}).get("reasoning_summary"),
            "controller_recommendation": (approval_packet or {}).get("controller_recommendation"),
            "verification_status": (bundle or {}).get("verification_result", {}).get("overall_status") or (bundle or {}).get("reviewed_proposal", {}).get("verifier_recommendation"),
            "repair_status": (repair_packet.get("packet", {}) or {}).get("repair_status") if repair_packet else None,
            "approval_status": approval_status,
            "implementation_verifier_status": (implementation_verifier_reference or {}).get("overall_status"),
            "suitability_assessment": (implementation_verifier_reference or {}).get("suitability_status") or ("potentially suitable" if (approval_packet or {}).get("candidate_name") else None),
            "readiness_assessment": (candidate_decision or {}).get("readiness_class") or (repair_packet.get("packet", {}) or {}).get("readiness_outcome") if repair_packet else None,
            "applicability_summary": (candidate_decision or {}).get("applicability_status") or None,
            "provenance_completeness": (candidate_decision or {}).get("provenance_completeness"),
            "evidence_completeness": (candidate_decision or {}).get("evidence_completeness"),
            "evidence_excerpts": evidence_refs[:6],
            "evidence_ids": [item for item in evidence_ids if item],
            "missing_information": list(dict.fromkeys(item for item in missing_information if item)),
            "blocking_issues": list(dict.fromkeys(item for item in blocking_issues if item)),
            "requested_revisions": requested_revisions,
            "recommended_next_steps": list(dict.fromkeys(next_steps)),
            "human_review_required": True,
            "pending_item": pending_item,
            "bundle": {
                "source_builder_packet_id": (bundle or {}).get("source_builder_packet_id"),
                "proposal_id": (bundle or {}).get("proposal_id"),
                "reviewed_proposal_id": (bundle or {}).get("reviewed_proposal_id"),
                "verification_result_id": (bundle or {}).get("verification_result_id"),
                "controller_decision_id": (bundle or {}).get("controller_decision_id"),
                "builder_proposal_path": None,
                "verification_result_path": None,
                "controller_decision_path": None,
                "verification_result": (bundle or {}).get("verification_result", {}),
                "reviewed_proposal": (bundle or {}).get("reviewed_proposal", {}),
                "controller_decision": (bundle or {}).get("controller_decision", {}),
            },
            "approval_packet": approval_packet,
            "approval_packet_path": str(approval_packet_paths.get(record_id)) if approval_packet_paths.get(record_id) else None,
            "approval_decision": approval_decision,
            "approval_decision_path": str(approval_decision_paths.get(record_id)) if approval_decision_paths.get(record_id) else None,
            "decision_template_path": str(template_paths.get(record_id)) if template_paths.get(record_id) else None,
            "repair_packet": repair_packet,
            "repair_packet_path": str(repair_packet_paths.get(record_id)) if repair_packet_paths.get(record_id) else None,
            "candidate_decision": candidate_decision,
            "implementation_verifier_reference": implementation_verifier_reference,
            "implementation_verifier_path": str(implementation_verifier_path) if implementation_verifier_path else None,
            "predicted_or_modeled_quantity": (approval_packet or {}).get("predicted_or_modeled_quantity"),
            **base,
        }
        candidate["workflow_trace"] = build_workflow_trace(candidate)
        candidates.append(candidate)
    return candidates
