"""Deterministic scientific checks for Phase 3C2 verification."""

from __future__ import annotations

import re
from typing import Any

from .constants import (
    READINESS_MISSING_IMPLEMENTATION_DETAILS,
    READINESS_MISSING_REQUIRED_INPUTS,
    READINESS_NOT_IMPLEMENTABLE,
    READINESS_READY_FOR_HUMAN_REVIEW,
    READINESS_UNSAFE_TO_RECOMMEND,
    STATUS_CONTRADICTED,
    STATUS_INSUFFICIENT_INFORMATION,
    STATUS_NOT_APPLICABLE,
    STATUS_SUPPORTED,
    STATUS_SUPPORTED_WITH_LIMITATIONS,
    STATUS_UNSUPPORTED,
)


def _claim(category: str, text: str, *, evidence_ids: list[str] | None = None, severity: str = "info") -> dict[str, Any]:
    return {
        "category": category,
        "text": text,
        "evidence_ids": list(evidence_ids or []),
        "severity": severity,
    }


def _normalize(text: str | None) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


def _bundle(packet: dict[str, Any]) -> dict[str, Any] | None:
    return packet.get("selected_support_bundle")


def _proposal(packet: dict[str, Any]) -> dict[str, Any]:
    return packet["implementation_proposal"]


def _available_evidence_ids(packet: dict[str, Any]) -> set[str]:
    ids = {item.get("node_id") for item in packet.get("evidence_references", []) if item.get("node_id")}
    for item in (_bundle(packet) or {}).get("evidence", []):
        if item.get("node_id"):
            ids.add(item["node_id"])
    return ids


def check_packet_safety(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    blockers: list[dict[str, Any]] = []
    warnings: list[str] = []
    if proposal.get("authoritative") is not False:
        blockers.append(_claim("authority", "The implementation proposal is incorrectly marked authoritative.", severity="blocker"))
    if proposal.get("executable") is not False:
        blockers.append(_claim("execution", "The implementation proposal is incorrectly marked executable.", severity="blocker"))
    if packet.get("execution_mode") == "REAL_GOVERNED" and proposal.get("synthetic_evaluation"):
        blockers.append(_claim("synthetic_leakage", "Synthetic evaluation content leaked into a real governed verification packet.", severity="blocker"))
    if packet.get("execution_mode") == "REAL_GOVERNED" and proposal.get("recommendation_state") == "NO_APPROVED_MODEL":
        warnings.append("No Controller-approved active engineering model is available for real governed verification.")
    return {"blockers": blockers, "warnings": warnings}


def check_equation_identity(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    bundle = _bundle(packet)
    equation_record = packet.get("governed_equation_record") or {}
    if bundle is None:
        return {
            "status": STATUS_INSUFFICIENT_INFORMATION,
            "supported": [],
            "limitations": [],
            "unsupported": [],
            "contradicted": [],
            "missing": [_claim("equation_identity", "No selected governed support bundle is available for equation verification.", severity="blocker")],
        }
    evidence_ids = [item.get("node_id") for item in bundle.get("evidence", []) if item.get("node_id")]
    proposal_eq = proposal.get("equation")
    bundle_eq = bundle.get("equation")
    record_eq = (equation_record.get("attributes", {}) or {}).get("normalized_equation") or (equation_record.get("attributes", {}) or {}).get("original_equation")
    supported = []
    contradicted = []
    if proposal_eq and bundle_eq and proposal_eq == bundle_eq:
        supported.append(_claim("equation_identity", "The proposal preserves the exact equation text from the governed support bundle.", evidence_ids=evidence_ids))
    elif proposal_eq or bundle_eq:
        contradicted.append(_claim("equation_identity", "The proposal equation text does not match the governed support bundle.", evidence_ids=evidence_ids, severity="blocker"))
    if proposal_eq and record_eq and proposal_eq == record_eq:
        supported.append(_claim("equation_identity", "The proposal equation text matches the governed EquationModel record.", evidence_ids=evidence_ids))
    elif proposal_eq and record_eq:
        contradicted.append(_claim("equation_identity", "The proposal equation text does not match the governed EquationModel node.", evidence_ids=evidence_ids, severity="blocker"))
    if proposal.get("selected_model", {}).get("candidate_record_id") == bundle.get("candidate_record_id"):
        supported.append(_claim("equation_identity", "The selected model ID aligns with the selected support bundle.", evidence_ids=evidence_ids))
    else:
        contradicted.append(_claim("equation_identity", "The selected model ID does not align with the selected support bundle.", evidence_ids=evidence_ids, severity="blocker"))
    status = STATUS_SUPPORTED if supported and not contradicted else STATUS_CONTRADICTED if contradicted else STATUS_INSUFFICIENT_INFORMATION
    return {"status": status, "supported": supported, "limitations": [], "unsupported": [], "contradicted": contradicted, "missing": []}


def check_output_quantity(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    requested = _normalize(proposal.get("requested_quantity_or_objective"))
    predicted = _normalize(proposal.get("predicted_output"))
    if not requested or not predicted:
        return {
            "status": STATUS_INSUFFICIENT_INFORMATION,
            "supported": [],
            "limitations": [],
            "unsupported": [],
            "contradicted": [],
            "missing": [_claim("output_quantity", "The requested quantity or model output is missing, so quantity compatibility cannot be verified.")],
        }
    if requested in predicted or predicted in requested:
        return {
            "status": STATUS_SUPPORTED,
            "supported": [_claim("output_quantity", "The proposal output quantity matches the user-requested objective.")],
            "limitations": [],
            "unsupported": [],
            "contradicted": [],
            "missing": [],
        }
    return {
        "status": STATUS_UNSUPPORTED,
        "supported": [],
        "limitations": [],
        "unsupported": [_claim("output_quantity", f"The proposal predicts '{proposal.get('predicted_output')}' instead of the requested quantity '{proposal.get('requested_quantity_or_objective')}'.", severity="blocker")],
        "contradicted": [],
        "missing": [],
    }


def check_measurement_vs_prediction(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    intent = proposal.get("interpreted_intent", {})
    if not intent.get("measurement_requested"):
        return {"status": STATUS_SUPPORTED, "supported": [], "limitations": [], "unsupported": [], "contradicted": [], "missing": []}
    procedure_text = " ".join(
        str(item.get("instruction") or item.get("description") or item.get("label") or "").lower()
        for item in (_bundle(packet) or {}).get("implementation_procedure", [])
    )
    if any(token in procedure_text for token in ("measure", "measurement", "sensor", "experiment")):
        return {"status": STATUS_SUPPORTED, "supported": [_claim("measurement_vs_prediction", "The packet contains measurement-oriented procedure evidence.")], "limitations": [], "unsupported": [], "contradicted": [], "missing": []}
    return {
        "status": STATUS_NOT_APPLICABLE,
        "supported": [],
        "limitations": [],
        "unsupported": [_claim("measurement_vs_prediction", "The proposal addresses a predictive equation but does not supply a grounded measurement procedure.", severity="blocker")],
        "contradicted": [],
        "missing": [],
    }


def check_variable_definitions(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    definitions = list(proposal.get("variable_definitions", [])) + list(proposal.get("parameter_definitions", []))
    if not definitions:
        return {"status": STATUS_INSUFFICIENT_INFORMATION, "supported": [], "limitations": [], "unsupported": [], "contradicted": [], "missing": [_claim("variable_definitions", "No variable or parameter definitions were provided for verification.")] }
    seen: set[str] = set()
    unsupported: list[dict[str, Any]] = []
    supported: list[dict[str, Any]] = []
    limitations: list[dict[str, Any]] = []
    for item in definitions:
        symbol = item.get("symbol")
        label = item.get("label")
        if not symbol and not label:
            unsupported.append(_claim("variable_definitions", "A variable or parameter entry is missing both symbol and label.", severity="blocker"))
            continue
        key = (symbol or label).lower()
        if key in seen:
            unsupported.append(_claim("variable_definitions", f"Duplicate variable or parameter identifier detected: {symbol or label}.", severity="blocker"))
        seen.add(key)
        if not item.get("description"):
            limitations.append(_claim("variable_definitions", f"{symbol or label} lacks an explicit description and may be ambiguous."))
        else:
            supported.append(_claim("variable_definitions", f"{symbol or label} is explicitly defined for implementation review."))
    status = STATUS_SUPPORTED if supported and not unsupported and not limitations else STATUS_SUPPORTED_WITH_LIMITATIONS if not unsupported else STATUS_UNSUPPORTED
    return {"status": status, "supported": supported, "limitations": limitations, "unsupported": unsupported, "contradicted": [], "missing": []}


def check_units_and_dimensions(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    supported_units = [item for item in proposal.get("supported_units", []) if item]
    unit_status = STATUS_SUPPORTED if supported_units else STATUS_INSUFFICIENT_INFORMATION
    dimensional_status = STATUS_INSUFFICIENT_INFORMATION
    warnings: list[dict[str, Any]] = []
    unsupported: list[dict[str, Any]] = []
    seen: set[str] = set()
    for entry in proposal.get("required_inputs", []):
        unit = entry.get("unit")
        symbol = entry.get("symbol") or entry.get("label")
        if isinstance(unit, dict):
            unit_text = unit.get("unit_text")
        else:
            unit_text = unit
        if symbol and unit_text:
            key = f"{symbol}:{unit_text}"
            if symbol in seen and key not in seen:
                unsupported.append(_claim("units", f"Conflicting unit assignments detected for {symbol}.", severity="blocker"))
            seen.add(symbol)
            seen.add(key)
    if supported_units and not unsupported:
        dimensional_status = STATUS_SUPPORTED_WITH_LIMITATIONS
        warnings.append(_claim("dimensions", "Unit metadata exists, but full dimensional consistency cannot be proven from the available packet alone."))
    return {
        "unit_status": unit_status,
        "dimensional_status": STATUS_UNSUPPORTED if unsupported else dimensional_status,
        "supported": [_claim("units", "Supported unit metadata is present for at least part of the implementation packet.")] if supported_units else [],
        "limitations": warnings,
        "unsupported": unsupported,
        "contradicted": [],
        "missing": [] if supported_units else [_claim("units", "No explicit supported unit set is available for deterministic dimensional verification.")],
    }


def check_applicability(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    request = packet.get("engineering_request", {}).get("engineering_query", {})
    requested_materials = {_normalize(item) for item in request.get("known_materials", [])}
    applicable_materials = {_normalize(item.get("normalized_identifier") or item.get("label")) for item in proposal.get("material_applicability", [])}
    material_status = STATUS_INSUFFICIENT_INFORMATION
    regime_status = STATUS_INSUFFICIENT_INFORMATION
    condition_status = STATUS_INSUFFICIENT_INFORMATION
    supported: list[dict[str, Any]] = []
    unsupported: list[dict[str, Any]] = []
    missing: list[dict[str, Any]] = []
    if requested_materials:
        if applicable_materials and requested_materials <= applicable_materials:
            material_status = STATUS_SUPPORTED
            supported.append(_claim("material_applicability", "The requested material is explicitly listed as applicable."))
        elif applicable_materials:
            material_status = STATUS_NOT_APPLICABLE
            unsupported.append(_claim("material_applicability", "The requested material is not present in the supported applicability set.", severity="blocker"))
        else:
            missing.append(_claim("material_applicability", "No grounded material applicability metadata is available."))
    regimes = [item.lower() for item in proposal.get("process_or_regime_applicability", [])]
    requested_regimes = [item.lower() for item in request.get("known_regimes", [])]
    if requested_regimes:
        if regimes and all(any(req in regime for regime in regimes) for req in requested_regimes):
            regime_status = STATUS_SUPPORTED
            supported.append(_claim("regime_applicability", "The requested regime matches the supported regime description."))
        elif regimes:
            regime_status = STATUS_NOT_APPLICABLE
            unsupported.append(_claim("regime_applicability", "The requested regime does not match the supported regime description.", severity="blocker"))
        else:
            missing.append(_claim("regime_applicability", "No grounded regime applicability metadata is available."))
    if proposal.get("operating_condition_applicability"):
        condition_status = STATUS_SUPPORTED_WITH_LIMITATIONS
        supported.append(_claim("operating_conditions", "Operating-condition context is present, but explicit validity ranges remain incomplete."))
    else:
        missing.append(_claim("operating_conditions", "No explicit operating-condition applicability metadata is available."))
    return {
        "material_status": material_status,
        "regime_status": regime_status,
        "condition_status": condition_status,
        "supported": supported,
        "limitations": [],
        "unsupported": unsupported,
        "contradicted": [],
        "missing": missing,
    }


def check_required_inputs(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    missing_inputs = proposal.get("missing_required_inputs", [])
    if missing_inputs:
        return {
            "status": STATUS_UNSUPPORTED,
            "readiness": READINESS_MISSING_REQUIRED_INPUTS,
            "supported": [],
            "limitations": [],
            "unsupported": [_claim("required_inputs", f"Missing required inputs block implementation: {', '.join(item.get('label', '') for item in missing_inputs)}.", severity="blocker")],
            "contradicted": [],
            "missing": [],
        }
    if proposal.get("required_inputs"):
        return {
            "status": STATUS_SUPPORTED,
            "readiness": READINESS_PARTIALLY_SPECIFIED,
            "supported": [_claim("required_inputs", "All currently modeled required inputs are accounted for in the proposal packet.")],
            "limitations": [],
            "unsupported": [],
            "contradicted": [],
            "missing": [],
        }
    return {
        "status": STATUS_INSUFFICIENT_INFORMATION,
        "readiness": READINESS_NOT_IMPLEMENTABLE,
        "supported": [],
        "limitations": [],
        "unsupported": [],
        "contradicted": [],
        "missing": [_claim("required_inputs", "The proposal does not document a grounded required-input set.")],
    }


def check_assumptions_and_conditions(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    assumptions_status = STATUS_SUPPORTED_WITH_LIMITATIONS if proposal.get("assumptions") else STATUS_INSUFFICIENT_INFORMATION
    boundary_status = STATUS_SUPPORTED if proposal.get("boundary_conditions") else STATUS_INSUFFICIENT_INFORMATION
    missing = []
    if not proposal.get("assumptions"):
        missing.append(_claim("assumptions", "No grounded assumptions are available for suitability review."))
    if not proposal.get("boundary_conditions"):
        missing.append(_claim("boundary_conditions", "No grounded boundary conditions are available for suitability review."))
    return {"assumptions_status": assumptions_status, "boundary_status": boundary_status, "missing": missing}


def check_implementation_steps(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    steps = proposal.get("ordered_implementation_steps", [])
    if not steps:
        return {
            "status": STATUS_INSUFFICIENT_INFORMATION,
            "readiness": READINESS_MISSING_IMPLEMENTATION_DETAILS,
            "supported": [],
            "limitations": [],
            "unsupported": [],
            "contradicted": [],
            "missing": [_claim("implementation_steps", "No ordered implementation steps are available for review.")],
        }
    expected_order = list(range(1, len(steps) + 1))
    actual_order = [item.get("order") for item in steps]
    unsupported: list[dict[str, Any]] = []
    limitations: list[dict[str, Any]] = []
    if actual_order != expected_order:
        unsupported.append(_claim("implementation_steps", "Implementation steps are not strictly ordered without gaps.", severity="blocker"))
    for item in steps:
        instruction = _normalize(item.get("instruction"))
        if "default" in instruction or "set to" in instruction or "assume value" in instruction:
            limitations.append(_claim("implementation_steps", f"Step {item.get('order')} may rely on an unsupported default or constant: {item.get('instruction')}"))
    status = STATUS_SUPPORTED if not unsupported and not limitations else STATUS_SUPPORTED_WITH_LIMITATIONS if not unsupported else STATUS_UNSUPPORTED
    readiness = READINESS_READY_FOR_HUMAN_REVIEW if status == STATUS_SUPPORTED else READINESS_PARTIALLY_SPECIFIED if status == STATUS_SUPPORTED_WITH_LIMITATIONS else READINESS_UNSAFE_TO_RECOMMEND
    return {
        "status": status,
        "readiness": readiness,
        "supported": [_claim("implementation_steps", "Implementation steps are ordered deterministically and can be reviewed sequentially.")] if not unsupported else [],
        "limitations": limitations,
        "unsupported": unsupported,
        "contradicted": [],
        "missing": [],
    }


def check_numerical_method(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    notes = proposal.get("numerical_considerations", [])
    if notes:
        return {
            "status": STATUS_SUPPORTED_WITH_LIMITATIONS,
            "supported": [_claim("numerical_method", "Numerical considerations are present but not sufficient to claim executable readiness.")],
            "limitations": [_claim("numerical_method", note) for note in notes[:5]],
            "unsupported": [],
            "contradicted": [],
            "missing": [],
        }
    return {
        "status": STATUS_INSUFFICIENT_INFORMATION,
        "supported": [],
        "limitations": [],
        "unsupported": [],
        "contradicted": [],
        "missing": [_claim("numerical_method", "No grounded numerical-method details are available for solver or stability review.")],
    }


def check_evidence_and_provenance(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    available_ids = _available_evidence_ids(packet)
    missing_refs: list[dict[str, Any]] = []
    for statement in proposal.get("implementation_statements", []):
        for evidence_id in statement.get("evidence_ids", []):
            if evidence_id not in available_ids:
                missing_refs.append(_claim("evidence", f"Implementation statement references missing evidence ID {evidence_id}.", severity="blocker"))
    provenance = packet.get("provenance_metadata", {})
    provenance_missing = not provenance.get("paper_id") or provenance.get("page") in (None, "")
    status = STATUS_SUPPORTED if available_ids and not missing_refs and not provenance_missing else STATUS_UNSUPPORTED if missing_refs else STATUS_INSUFFICIENT_INFORMATION
    missing = []
    if provenance_missing:
        missing.append(_claim("provenance", "Paper/page provenance is incomplete in the verification packet."))
    if not available_ids:
        missing.append(_claim("evidence", "No evidence references are available in the verification packet."))
    return {
        "evidence_status": STATUS_UNSUPPORTED if missing_refs else STATUS_SUPPORTED_WITH_LIMITATIONS if available_ids else STATUS_INSUFFICIENT_INFORMATION,
        "provenance_status": STATUS_SUPPORTED if not provenance_missing else STATUS_INSUFFICIENT_INFORMATION,
        "supported": [_claim("evidence", "Evidence references are attached to the verification packet.")] if available_ids else [],
        "limitations": [],
        "unsupported": missing_refs,
        "contradicted": [],
        "missing": missing,
    }


def check_validation_plan(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = _proposal(packet)
    checks = proposal.get("validation_checks", [])
    if checks:
        return {
            "status": STATUS_SUPPORTED_WITH_LIMITATIONS,
            "supported": [_claim("validation_plan", "The proposal includes explicit validation checks.")],
            "limitations": [],
            "unsupported": [],
            "contradicted": [],
            "missing": [],
        }
    return {
        "status": STATUS_INSUFFICIENT_INFORMATION,
        "supported": [],
        "limitations": [],
        "unsupported": [],
        "contradicted": [],
        "missing": [_claim("validation_plan", "No grounded validation plan is available for the proposed implementation.")],
    }
