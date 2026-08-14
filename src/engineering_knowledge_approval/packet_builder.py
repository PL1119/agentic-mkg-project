"""Human approval packet construction for Phase 3C3."""

from __future__ import annotations

import hashlib
import json
import re
from copy import deepcopy
from pathlib import Path
from typing import Any

from src.engineering_knowledge.serialization import load_json_file
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles

from .constants import (
    APPROVAL_STATUS_AWAITING_HUMAN_APPROVAL,
    HUMAN_APPROVAL_PACKET_SCHEMA_VERSION,
    IMPLEMENTATION_VERIFIER_OUTPUT_ROOT,
    REAL_MODE,
    REAL_PILOT_QUERY_SLUG,
    REAL_PILOT_RECORD_ID,
    REPAIR_OUTPUT_ROOT,
    REQUIRED_CONFIRMATION_TEXT,
    SYNTHETIC_MODE,
)


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _slugify(value: str, *, fallback: str) -> str:
    normalized = re.sub(r"[^a-z0-9]+", "_", str(value or "").lower()).strip("_")
    return normalized or fallback


def _dedupe_strings(values: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for item in values:
        text = str(item or "").strip()
        if not text or text in seen:
            continue
        seen.add(text)
        result.append(text)
    return result


def _effective_repaired_record(repair_document: dict[str, Any]) -> dict[str, Any]:
    current = deepcopy(repair_document.get("current_record", {}))
    repaired = deepcopy(repair_document.get("repaired_record", {}))
    if not repaired:
        return current
    merged = deepcopy(current)
    for key, value in repaired.items():
        if value in (None, "", [], {}):
            continue
        merged[key] = value
    return merged


def _labelled_quantities(values: list[dict[str, Any]]) -> list[str]:
    labels = []
    for item in values:
        label = item.get("symbol") or item.get("name") or item.get("description")
        if label:
            labels.append(str(label))
    return _dedupe_strings(labels)


def _expected_units(record: dict[str, Any]) -> list[str]:
    units: list[str] = []
    for bucket in ("inputs", "outputs", "variables", "parameters"):
        for item in record.get(bucket, []):
            unit = item.get("unit")
            if isinstance(unit, dict) and unit.get("unit_text"):
                units.append(unit["unit_text"])
            elif isinstance(unit, str) and unit.strip():
                units.append(unit.strip())
    return _dedupe_strings(units)


def _support_classification(support_rows: list[dict[str, Any]], blocking_gaps: list[str], unsupported_fields: list[str] | None = None) -> dict[str, Any]:
    buckets: dict[str, list[str]] = {
        "direct": [],
        "paraphrased": [],
        "inferred": [],
        "unresolved": list(blocking_gaps),
        "unsupported": list(unsupported_fields or []),
    }
    rows: list[dict[str, Any]] = []
    mapping = {"DIRECT": "direct", "PARAPHRASED": "paraphrased", "INFERRED": "inferred", "UNRESOLVED": "unresolved", "UNSUPPORTED": "unsupported"}
    for item in support_rows:
        label = str(item.get("label", "")).upper()
        bucket = mapping.get(label)
        field_path = str(item.get("field_path", "")).strip()
        if bucket and field_path and field_path not in buckets[bucket]:
            buckets[bucket].append(field_path)
        rows.append(
            {
                "field_path": field_path,
                "support_label": label or "UNKNOWN",
                "supporting_text": item.get("supporting_text"),
                "rationale": item.get("rationale"),
                "warning": item.get("warning"),
                "paper_id": item.get("paper_id"),
                "page": item.get("page"),
                "section_id": item.get("section_id"),
                "section_name": item.get("section_name"),
            }
        )
    return {"buckets": buckets, "rows": rows}


def _blocking_issues(blocking_gaps: list[str], required_warnings: list[str]) -> list[dict[str, Any]]:
    issue_map = {
        "units": "Units are still unresolved and should not be inferred.",
        "validity_ranges": "Validity ranges remain incomplete.",
        "invalidity_conditions": "Invalidity conditions remain incomplete.",
        "boundary_conditions": "Boundary conditions remain incomplete.",
        "initial_conditions": "Initial conditions remain incomplete.",
    }
    issues = [
        {
            "field": gap,
            "severity": "blocking",
            "reason": issue_map.get(gap, "This field remains unresolved."),
        }
        for gap in blocking_gaps
    ]
    for warning in required_warnings:
        issues.append({"field": "required_warning", "severity": "warning", "reason": warning})
    return issues


def _recommended_decisions(blocking_gaps: list[str]) -> list[str]:
    if blocking_gaps:
        return ["APPROVE_WITH_LIMITATIONS", "REQUEST_REVISION", "HOLD_FOR_MORE_EVIDENCE", "REJECT"]
    return ["APPROVE", "APPROVE_WITH_LIMITATIONS", "REQUEST_REVISION", "HOLD_FOR_MORE_EVIDENCE", "REJECT"]


def _controller_recommendation(blocking_gaps: list[str]) -> str:
    if blocking_gaps:
        return "RECOMMEND_APPROVE_WITH_LIMITATIONS"
    return "RECOMMEND_APPROVE"


def _approve_with_limitations_options(record: dict[str, Any], blocking_gaps: list[str], required_warnings: list[str]) -> list[dict[str, Any]]:
    base_limitations = [
        "Use only as a source-scoped engineering relation tied to the cited LPBF SPH context.",
        "Do not generalize to uncited materials, operating windows, or alternate physics regimes.",
        "Do not execute a numerical prediction until units, boundary conditions, initial conditions, and validity ranges are explicitly completed.",
    ]
    return [
        {
            "option_id": "qualitative_source_scoped_only",
            "title": "Qualitative source-scoped approval only",
            "promotion_eligible_now": True,
            "approved_limitations": base_limitations,
            "required_warnings": _dedupe_strings(required_warnings + ["Human approval cannot remove unresolved scientific gaps."]),
            "still_blocked_by": list(blocking_gaps),
        },
        {
            "option_id": "implementation_waiting_for_evidence_completion",
            "title": "Prepare downstream display only after evidence completion",
            "promotion_eligible_now": False,
            "approved_limitations": base_limitations + ["Treat the relation as a pending candidate until the missing engineering constraints are resolved."],
            "required_warnings": _dedupe_strings(required_warnings + ["This model is not yet ready for governed numerical use."]),
            "still_blocked_by": list(blocking_gaps),
        },
    ]


def load_real_candidate_context(record_id: str = REAL_PILOT_RECORD_ID) -> dict[str, Any]:
    bundles = load_real_proposal_bundles()
    bundle = next(item for item in bundles if item["record_id"] == record_id)
    repaired_record = load_json_file(REPAIR_OUTPUT_ROOT / "repaired_records" / f"{record_id}.json")
    repair_review = load_json_file(REPAIR_OUTPUT_ROOT / "review_packets" / f"{record_id}.json")
    repair_template = load_json_file(REPAIR_OUTPUT_ROOT / "approval_templates" / f"{record_id}.json")
    implementation_verification_path = IMPLEMENTATION_VERIFIER_OUTPUT_ROOT / "real_evaluation" / "verification_results" / f"{REAL_PILOT_QUERY_SLUG}_verification.json"
    implementation_verification = load_json_file(implementation_verification_path) if implementation_verification_path.exists() else None
    return {
        "record_id": record_id,
        "slug": _slugify(bundle["record"].get("name", ""), fallback=record_id.lower()),
        "bundle": bundle,
        "repaired_record": repaired_record,
        "repair_review": repair_review,
        "repair_template": repair_template,
        "implementation_verification": implementation_verification,
    }


def load_real_candidate_contexts(record_ids: list[str] | None = None) -> list[dict[str, Any]]:
    bundles_by_record_id = {item["record_id"]: item for item in load_real_proposal_bundles()}
    repaired_record_paths = sorted((REPAIR_OUTPUT_ROOT / "repaired_records").glob("*.json"))
    contexts: list[dict[str, Any]] = []
    for path in repaired_record_paths:
        record_id = path.stem
        if record_ids is not None and record_id not in record_ids:
            continue
        if record_id not in bundles_by_record_id:
            continue
        review_packet_path = REPAIR_OUTPUT_ROOT / "review_packets" / f"{record_id}.json"
        approval_template_path = REPAIR_OUTPUT_ROOT / "approval_templates" / f"{record_id}.json"
        if not review_packet_path.exists() or not approval_template_path.exists():
            continue
        contexts.append(load_real_candidate_context(record_id=record_id))
    contexts.sort(key=lambda item: (str(item["slug"]), str(item["record_id"])))
    return contexts


def build_synthetic_candidate_context() -> dict[str, Any]:
    context = load_real_candidate_context()
    bundle = deepcopy(context["bundle"])
    record = deepcopy(context["repaired_record"]["current_record"])
    source_record_id = record["record_id"]
    evidence_ids = [item.get("evidence_id") for item in record.get("evidence", []) if item.get("evidence_id")]
    record["record_id"] = "synthetic_ekr_eq_recoil_pressure"
    record["name"] = "SYNTHETIC Temperature-dependent recoil pressure"
    record["purpose"] = "Synthetic approval-path evaluation for a recoil-pressure engineering relation."
    record["physical_meaning"] = "Synthetic governed model for recoil-pressure response in an explicitly gated evaluation graph."
    record["applicable_materials"] = ["SYNTHETIC_ALLOY_A"]
    record["applicable_regimes"] = ["Synthetic governed LPBF recoil-pressure evaluation"]
    record["inputs"] = [
        {
            "name": "surface temperature",
            "symbol": "T",
            "role": "input",
            "description": "Synthetic surface temperature input",
            "unit": {"unit_text": "K"},
            "value": None,
            "source_evidence": evidence_ids[:1],
        }
    ]
    record["variables"] = [
        {
            "name": "surface temperature",
            "symbol": "T",
            "role": "variable",
            "description": "Surface temperature at the melt-pool surface",
            "unit": {"unit_text": "K"},
            "value": None,
            "source_evidence": evidence_ids[:1],
        }
    ]
    record["parameters"] = [
        {"name": "ambient pressure", "symbol": "P_a", "description": "Synthetic ambient pressure", "unit": {"unit_text": "Pa"}, "value": None, "source_evidence": evidence_ids[:1]},
        {"name": "enthalpy of evaporation", "symbol": "H_v", "description": "Synthetic enthalpy parameter", "unit": {"unit_text": "J/mol"}, "value": None, "source_evidence": evidence_ids[:1]},
        {"name": "molar weight", "symbol": "M_m", "description": "Synthetic molar weight parameter", "unit": {"unit_text": "kg/mol"}, "value": None, "source_evidence": evidence_ids[:1]},
        {"name": "molar gas constant", "symbol": "R", "description": "Synthetic gas constant", "unit": {"unit_text": "J/(mol*K)"}, "value": None, "source_evidence": evidence_ids[:1]},
        {"name": "boiling temperature", "symbol": "T_v", "description": "Synthetic boiling temperature parameter", "unit": {"unit_text": "K"}, "value": None, "source_evidence": evidence_ids[:1]},
    ]
    record["outputs"] = [
        {
            "name": "recoil pressure",
            "symbol": "\\hat{p}",
            "role": "output",
            "description": "Temperature-dependent recoil pressure",
            "unit": {"unit_text": "Pa"},
            "value": None,
            "source_evidence": evidence_ids[:1],
        }
    ]
    record["assumptions"] = [{"condition_type": "assumption", "description": "Applies to the melt-pool surface in the cited source-scoped setup.", "directly_extracted": True, "evidence": evidence_ids[:1], "structured_range": None}]
    record["initial_conditions"] = [{"condition_type": "initial_condition", "description": "Synthetic evaluation assumes a known surface temperature field.", "directly_extracted": False, "evidence": evidence_ids[:1], "structured_range": None}]
    record["boundary_conditions"] = [{"condition_type": "boundary_condition", "description": "Synthetic evaluation assumes a governed LPBF surface boundary.", "directly_extracted": False, "evidence": evidence_ids[:1], "structured_range": None}]
    record["validity_conditions"] = [{"condition_type": "validity_condition", "description": "Use only within the synthetic governed LPBF recoil-pressure evaluation scope.", "directly_extracted": False, "evidence": evidence_ids[:1], "structured_range": {"minimum": 1000, "maximum": 2500, "unit_text": "K"}}]
    record["invalidity_conditions"] = [{"condition_type": "invalidity_condition", "description": "Do not use outside the explicit synthetic evaluation scope.", "directly_extracted": False, "evidence": evidence_ids[:1], "structured_range": None}]
    record["implementation_procedure"] = [
        {"order": 1, "instruction": "Collect T, P_a, H_v, M_m, R, and T_v from the approved synthetic support bundle.", "required_inputs": ["T", "P_a", "H_v", "M_m", "R", "T_v"], "produced_outputs": [], "supporting_evidence": evidence_ids[:2], "unit_notes": ["Use SI units throughout."], "warnings": []},
        {"order": 2, "instruction": "Evaluate the recoil-pressure equation exactly as written and preserve the traceability IDs.", "required_inputs": ["T", "P_a", "H_v", "M_m", "R", "T_v"], "produced_outputs": ["recoil pressure"], "supporting_evidence": evidence_ids[:2], "unit_notes": ["Result is expressed in pascals."], "warnings": []},
    ]
    record["numerical_considerations"] = ["Synthetic evaluation assumes SI units and explicit provenance preservation."]
    record["limitations"] = ["SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE"]
    record["verification_status"] = "verified"
    bundle["proposal_id"] = "synthetic_proposal_recoil_pressure"
    bundle["reviewed_proposal_id"] = "synthetic_reviewed_proposal_recoil_pressure"
    bundle["record_id"] = record["record_id"]
    bundle["controller_packet_id"] = "synthetic_controller_packet_recoil_pressure"
    bundle["controller_decision_id"] = "synthetic_controller_decision_recoil_pressure"
    bundle["verification_result_id"] = "synthetic_verification_recoil_pressure"
    bundle["source_builder_packet_id"] = "synthetic_builder_packet_recoil_pressure"
    bundle["builder_proposal"]["proposal_id"] = "synthetic_builder_proposal_recoil_pressure"
    bundle["reviewed_proposal"]["proposal_id"] = bundle["reviewed_proposal_id"]
    bundle["reviewed_proposal"]["original_proposal_id"] = bundle["proposal_id"]
    bundle["reviewed_proposal"]["verifier_recommendation"] = "verified"
    bundle["reviewed_proposal"]["original_proposal"]["proposed_payload"]["record"] = deepcopy(record)
    bundle["reviewed_proposal"]["original_proposal"]["proposed_payload"]["field_support_annotations"] = [
        {"field_path": "original_equation", "label": "direct"},
        {"field_path": "variables", "label": "direct"},
        {"field_path": "parameters", "label": "direct"},
        {"field_path": "outputs", "label": "direct"},
        {"field_path": "implementation_procedure", "label": "direct"},
    ]
    bundle["verification_result"]["verification_id"] = bundle["verification_result_id"]
    bundle["verification_result"]["recommended_lifecycle_status"] = "verified"
    bundle["verification_result"]["overall_status"] = "verified"
    bundle["verification_result"]["overall_summary"] = "Synthetic evaluation bundle with complete approval-path support."
    for category in bundle["verification_result"].get("category_results", []):
        category["status"] = "supported"
        category["severity"] = "informational"
        category["required_follow_up"] = []
    bundle["controller_packet"]["controller_packet_id"] = bundle["controller_packet_id"]
    bundle["controller_packet"]["subject_record_id"] = record["record_id"]
    bundle["controller_packet"]["reviewed_proposal_id"] = bundle["reviewed_proposal_id"]
    bundle["controller_packet"]["verification_result_id"] = bundle["verification_result_id"]
    bundle["controller_packet"]["original_builder_proposal_id"] = bundle["builder_proposal"]["proposal_id"]
    bundle["controller_packet"]["reviewed_proposal"] = deepcopy(bundle["reviewed_proposal"])
    bundle["controller_packet"]["verification_result"] = deepcopy(bundle["verification_result"])
    bundle["controller_packet"]["traceability"]["source_record_id"] = record["record_id"]
    bundle["controller_decision"]["decision_id"] = bundle["controller_decision_id"]
    bundle["controller_decision"]["action"] = "ACCEPT"
    bundle["controller_decision"]["reasoning_summary"] = "Synthetic approval-path controller acceptance."
    bundle["controller_decision"]["verification_result_id"] = bundle["verification_result_id"]
    bundle["controller_decision"]["reviewed_proposal_id"] = bundle["reviewed_proposal_id"]
    bundle["record"] = deepcopy(record)
    bundle["materialization_input"]["source_record_id"] = record["record_id"]
    bundle["materialization_input"]["proposal_id"] = bundle["reviewed_proposal_id"]
    bundle["materialization_input"]["controller_packet_id"] = bundle["controller_packet_id"]
    bundle["materialization_input"]["controller_decision_id"] = bundle["controller_decision_id"]
    bundle["materialization_input"]["verification_result_id"] = bundle["verification_result_id"]
    bundle["materialization_input"]["record_name"] = record["name"]
    bundle["materialization_input"]["paper_id"] = bundle["controller_packet"]["traceability"].get("paper_id", "")
    bundle["materialization_input"]["record"] = deepcopy(record)
    bundle["materialization_input"]["reviewed_proposal"] = deepcopy(bundle["reviewed_proposal"])
    bundle["materialization_input"]["verification_result"] = deepcopy(bundle["verification_result"])
    bundle["materialization_input"]["controller_packet"] = deepcopy(bundle["controller_packet"])
    bundle["materialization_input"]["controller_decision"] = deepcopy(bundle["controller_decision"])
    bundle["materialization_input"]["traceability"]["reviewed_proposal_id"] = bundle["reviewed_proposal_id"]
    bundle["materialization_input"]["traceability"]["verification_result_id"] = bundle["verification_result_id"]

    support_rows = [
        {"field_path": "original_equation", "label": "DIRECT", "supporting_text": record["original_equation"], "rationale": None, "warning": None, "paper_id": record["provenance"]["paper_id"], "page": record["provenance"]["page"], "section_id": record["provenance"]["section_id"], "section_name": record["provenance"]["section_name"]},
        {"field_path": "variables", "label": "DIRECT", "supporting_text": "Synthetic evaluation defines all required variables explicitly.", "rationale": None, "warning": None, "paper_id": record["provenance"]["paper_id"], "page": record["provenance"]["page"], "section_id": record["provenance"]["section_id"], "section_name": record["provenance"]["section_name"]},
        {"field_path": "parameters", "label": "DIRECT", "supporting_text": "Synthetic evaluation defines all required parameters explicitly.", "rationale": None, "warning": None, "paper_id": record["provenance"]["paper_id"], "page": record["provenance"]["page"], "section_id": record["provenance"]["section_id"], "section_name": record["provenance"]["section_name"]},
        {"field_path": "implementation_procedure", "label": "DIRECT", "supporting_text": "Synthetic evaluation provides explicit ordered implementation steps.", "rationale": None, "warning": None, "paper_id": record["provenance"]["paper_id"], "page": record["provenance"]["page"], "section_id": record["provenance"]["section_id"], "section_name": record["provenance"]["section_name"]},
    ]
    return {
        "bundle": bundle,
        "repaired_record": {"authoritative": False, "current_record": record, "blocking_gaps_remaining": [], "source_record_id": source_record_id},
        "repair_review": {"packet": {"support_table": support_rows, "blocking_gaps": [], "allowed_human_decisions": ["APPROVE", "APPROVE_WITH_LIMITATIONS", "REQUEST_REVISION", "HOLD_FOR_MORE_EVIDENCE", "REJECT"]}},
        "repair_template": None,
        "implementation_verification": None,
    }


def build_human_approval_packet(context: dict[str, Any], *, data_mode: str = REAL_MODE) -> dict[str, Any]:
    bundle = context["bundle"]
    record = _effective_repaired_record(context["repaired_record"])
    review_packet = context["repair_review"]["packet"]
    implementation_verification = context.get("implementation_verification")
    support_rows = list(review_packet.get("support_table", []))
    blocking_gaps = list(review_packet.get("blocking_gaps", []))
    support = _support_classification(support_rows, blocking_gaps)
    required_warning_candidates = _dedupe_strings(
        [item.get("warning", "") for item in support_rows if item.get("warning")]
        + list(bundle["controller_decision"].get("requested_revisions", []))
        + list(record.get("limitations", []))
    )
    required_inputs = _dedupe_strings(
        _labelled_quantities(record.get("inputs", []))
        + _labelled_quantities(record.get("variables", []))
        + _labelled_quantities(record.get("parameters", []))
        + [item for step in record.get("implementation_procedure", []) for item in step.get("required_inputs", [])]
    )
    outputs = _dedupe_strings(_labelled_quantities(record.get("outputs", [])))
    allowed_applicability = {
        "materials": _dedupe_strings([item.get("label") or item.get("name") if isinstance(item, dict) else str(item) for item in record.get("applicable_materials", [])]),
        "regimes": _dedupe_strings(list(record.get("applicable_regimes", []))),
        "operating_conditions": _dedupe_strings([item.get("description") or item.get("label") for item in record.get("validity_conditions", []) if isinstance(item, dict)]),
    }
    packet_id = f"approval_packet_{_stable_hash([record['record_id'], data_mode, record.get('original_equation')])[:12]}"
    packet = {
        "approval_packet_id": packet_id,
        "approval_status": APPROVAL_STATUS_AWAITING_HUMAN_APPROVAL,
        "candidate_record_id": record["record_id"],
        "candidate_name": record.get("name"),
        "candidate_record_type": record.get("record_type"),
        "data_mode": data_mode,
        "authoritative": False,
        "equation_text": record.get("original_equation"),
        "normalized_equation": record.get("normalized_equation"),
        "predicted_or_modeled_quantity": outputs[0] if outputs else None,
        "intended_engineering_purpose": record.get("purpose"),
        "physical_meaning": record.get("physical_meaning"),
        "variables": list(record.get("variables", [])),
        "parameters": list(record.get("parameters", [])),
        "expected_units": _expected_units(record),
        "required_inputs": required_inputs,
        "outputs": list(record.get("outputs", [])),
        "assumptions": list(record.get("assumptions", [])),
        "initial_conditions": list(record.get("initial_conditions", [])),
        "boundary_conditions": list(record.get("boundary_conditions", [])),
        "applicable_materials": list(record.get("applicable_materials", [])),
        "applicable_regimes": list(record.get("applicable_regimes", [])),
        "operating_conditions": list(record.get("validity_conditions", [])),
        "validity_ranges": list(record.get("validity_ranges", [])),
        "invalidity_conditions": list(record.get("invalidity_conditions", [])),
        "implementation_procedure": list(record.get("implementation_procedure", [])),
        "numerical_considerations": list(record.get("numerical_considerations", [])),
        "calibration_requirements": list(record.get("calibration_requirements", [])),
        "validation_requirements": list(record.get("validity_conditions", [])),
        "limitations": list(record.get("limitations", [])),
        "unresolved_fields": list(blocking_gaps),
        "blocking_issues": _blocking_issues(blocking_gaps, required_warning_candidates),
        "required_warning_candidates": required_warning_candidates,
        "evidence_references": list(record.get("evidence", [])),
        "source_passage": (record.get("evidence", [{}])[0] or {}).get("evidence_text"),
        "source_references": [
            {
                "paper_id": record.get("provenance", {}).get("paper_id"),
                "page": record.get("provenance", {}).get("page"),
                "section_id": record.get("provenance", {}).get("section_id"),
                "section_name": record.get("provenance", {}).get("section_name"),
                "chunk_id": record.get("provenance", {}).get("chunk_id"),
                "source_file": record.get("provenance", {}).get("source_file"),
            }
        ],
        "builder_proposal_reference": {
            "proposal_id": bundle["proposal_id"],
            "builder_packet_id": bundle["source_builder_packet_id"],
        },
        "verifier_result_reference": {
            "reviewed_proposal_id": bundle["reviewed_proposal_id"],
            "verification_result_id": bundle["verification_result_id"],
        },
        "evidence_repair_reference": {
            "review_packet_id": context["repair_review"]["packet"].get("review_packet_id", context["repair_review"].get("review_packet_id", "")),
            "repaired_record_id": record["record_id"],
        },
        "prior_controller_decision_reference": {
            "controller_packet_id": bundle["controller_packet_id"],
            "controller_decision_id": bundle["controller_decision_id"],
            "action": bundle["controller_decision"].get("action"),
            "reasoning_summary": bundle["controller_decision"].get("reasoning_summary"),
        },
        "controller_recommendation": _controller_recommendation(blocking_gaps),
        "implementation_verification_reference": implementation_verification,
        "recommended_decision_options": _recommended_decisions(blocking_gaps),
        "available_human_decisions": ["APPROVE", "APPROVE_WITH_LIMITATIONS", "REQUEST_REVISION", "REJECT"],
        "numerical_use_supported": False,
        "numerical_use_warning": "Numerical use is not currently supported until units, boundary conditions, initial conditions, and validity ranges are completed.",
        "scientifically_defensible_approve_with_limitations_options": _approve_with_limitations_options(record, blocking_gaps, required_warning_candidates),
        "content_support": support,
        "allowed_applicability": allowed_applicability,
        "required_confirmation_text": REQUIRED_CONFIRMATION_TEXT,
        "human_decision_template_fields": [
            "reviewer_name",
            "reviewer_role",
            "review_date",
            "decision",
            "rationale",
            "approved_limitations",
            "optional_comments",
        ],
        "schema_version": HUMAN_APPROVAL_PACKET_SCHEMA_VERSION,
    }
    packet["packet_signature"] = _stable_hash([packet["approval_packet_id"], packet["candidate_record_id"], packet["data_mode"], packet["equation_text"], packet["required_inputs"], packet["unresolved_fields"]])
    return packet


def render_packet_markdown(packet: dict[str, Any]) -> str:
    lines = []
    if packet.get("data_mode") == SYNTHETIC_MODE:
        lines.extend(["# SYNTHETIC EVALUATION HUMAN APPROVAL PACKET", ""])
    else:
        lines.extend(["# Human Approval Packet", ""])
    lines.extend(
        [
            f"- Packet ID: `{packet['approval_packet_id']}`",
            f"- Candidate: `{packet['candidate_name']}` (`{packet['candidate_record_id']}`)",
            f"- Data mode: `{packet['data_mode']}`",
            f"- Approval status: `{packet.get('approval_status', '')}`",
            f"- Controller recommendation: `{packet.get('controller_recommendation', '')}`",
            "",
            "## Equation",
            packet.get("equation_text") or "UNKNOWN",
            "",
            "## Purpose",
            packet.get("intended_engineering_purpose") or "UNKNOWN",
            "",
            "## Physical meaning",
            packet.get("physical_meaning") or "UNKNOWN",
            "",
            "## Required inputs",
        ]
    )
    lines.extend([f"- {item}" for item in packet.get("required_inputs", [])] or ["- UNKNOWN"])
    lines.extend(["", "## Unresolved fields"])
    lines.extend([f"- {item}" for item in packet.get("unresolved_fields", [])] or ["- none"])
    lines.extend(["", "## Blocking issues"])
    lines.extend([f"- {item['field']}: {item['reason']}" for item in packet.get("blocking_issues", [])] or ["- none"])
    lines.extend(["", "## Required warnings"])
    lines.extend([f"- {item}" for item in packet.get("required_warning_candidates", [])] or ["- none"])
    lines.extend(["", "## Numerical use warning", packet.get("numerical_use_warning", "UNKNOWN")])
    lines.extend(["", "## Support classification"])
    for label, items in packet.get("content_support", {}).get("buckets", {}).items():
        lines.append(f"- {label}: {', '.join(items) if items else 'none'}")
    lines.extend(["", "## Recommended decision options"])
    lines.extend([f"- {item}" for item in packet.get("recommended_decision_options", [])])
    return "\n".join(lines)
