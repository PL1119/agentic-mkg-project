"""Deterministic Phase 3C2 implementation verifier."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from typing import Any

from src.engineering_knowledge import model_to_dict

from .checks import (
    check_applicability,
    check_assumptions_and_conditions,
    check_equation_identity,
    check_evidence_and_provenance,
    check_implementation_steps,
    check_measurement_vs_prediction,
    check_numerical_method,
    check_output_quantity,
    check_packet_safety,
    check_required_inputs,
    check_units_and_dimensions,
    check_validation_plan,
    check_variable_definitions,
)
from .constants import (
    OVERALL_CONTRADICTED,
    OVERALL_INSUFFICIENT_EVIDENCE,
    OVERALL_INVALID_PROPOSAL,
    OVERALL_MORE_INFORMATION_REQUIRED,
    OVERALL_NOT_SUITABLE,
    OVERALL_REVISION_REQUIRED,
    OVERALL_VERIFIED_FOR_PROPOSAL_REVIEW,
    OVERALL_VERIFIED_WITH_LIMITATIONS,
    READINESS_MISSING_REQUIRED_INPUTS,
    READINESS_NOT_IMPLEMENTABLE,
    READINESS_READY_FOR_HUMAN_REVIEW,
    READINESS_UNSAFE_TO_RECOMMEND,
    RESULT_SCHEMA_VERSION,
    STATUS_CONTRADICTED,
    STATUS_INSUFFICIENT_INFORMATION,
    STATUS_NOT_APPLICABLE,
    STATUS_SUPPORTED,
    STATUS_SUPPORTED_WITH_LIMITATIONS,
    STATUS_UNSUPPORTED,
    SUITABILITY_INSUFFICIENT_INFORMATION,
    SUITABILITY_NOT_SUITABLE,
    SUITABILITY_POTENTIALLY_SUITABLE,
    SUITABILITY_SUITABLE,
    VERIFIER_IDENTITY,
    VERIFIER_VERSION,
)
from .output_models import EngineeringImplementationVerificationResult, generate_verification_result_id


def _now_timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _signature(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def _collect_claims(*sections: dict[str, Any], key: str) -> list[dict[str, Any]]:
    claims: list[dict[str, Any]] = []
    for section in sections:
        claims.extend(section.get(key, []))
    return claims


def _blocking_claims_from_sections(*sections: dict[str, Any]) -> list[dict[str, Any]]:
    claims: list[dict[str, Any]] = []
    for key in ("unsupported", "contradicted", "missing"):
        for item in _collect_claims(*sections, key=key):
            if item.get("severity") == "blocker":
                claims.append(item)
    return claims


def _suitability_status(output_check: dict[str, Any], applicability: dict[str, Any], measurement: dict[str, Any], proposal: dict[str, Any]) -> str:
    if proposal.get("recommendation_state") == "NO_APPROVED_MODEL":
        return SUITABILITY_INSUFFICIENT_INFORMATION
    if output_check["status"] == STATUS_UNSUPPORTED or measurement["status"] == STATUS_NOT_APPLICABLE:
        return SUITABILITY_NOT_SUITABLE
    if applicability["material_status"] == STATUS_NOT_APPLICABLE or applicability["regime_status"] == STATUS_NOT_APPLICABLE:
        return SUITABILITY_NOT_SUITABLE
    if any(
        status in {STATUS_INSUFFICIENT_INFORMATION, STATUS_SUPPORTED_WITH_LIMITATIONS}
        for status in (
            applicability["material_status"],
            applicability["regime_status"],
            applicability["condition_status"],
        )
    ):
        return SUITABILITY_POTENTIALLY_SUITABLE
    return SUITABILITY_SUITABLE


def _readiness_status(required_inputs: dict[str, Any], steps: dict[str, Any], safety: dict[str, Any], proposal: dict[str, Any]) -> str:
    if safety["blockers"]:
        return READINESS_UNSAFE_TO_RECOMMEND
    if proposal.get("recommendation_state") == "NO_APPROVED_MODEL":
        return READINESS_NOT_IMPLEMENTABLE
    if required_inputs["readiness"] == READINESS_MISSING_REQUIRED_INPUTS:
        return READINESS_MISSING_REQUIRED_INPUTS
    if steps["readiness"] == READINESS_UNSAFE_TO_RECOMMEND:
        return READINESS_UNSAFE_TO_RECOMMEND
    if steps["readiness"] == READINESS_READY_FOR_HUMAN_REVIEW:
        return READINESS_READY_FOR_HUMAN_REVIEW
    return steps["readiness"]


def _overall_status(safety: dict[str, Any], equation: dict[str, Any], output: dict[str, Any], applicability: dict[str, Any], required_inputs: dict[str, Any], evidence: dict[str, Any], validation: dict[str, Any], proposal: dict[str, Any]) -> str:
    if safety["blockers"]:
        return OVERALL_INVALID_PROPOSAL
    if proposal.get("recommendation_state") == "NO_APPROVED_MODEL":
        return OVERALL_INSUFFICIENT_EVIDENCE
    if equation["status"] == STATUS_CONTRADICTED:
        return OVERALL_CONTRADICTED
    if output["status"] == STATUS_UNSUPPORTED or applicability["material_status"] == STATUS_NOT_APPLICABLE or applicability["regime_status"] == STATUS_NOT_APPLICABLE:
        return OVERALL_NOT_SUITABLE
    blockers = _collect_claims(output, applicability, required_inputs, evidence, key="unsupported") + _collect_claims(output, applicability, required_inputs, evidence, key="contradicted")
    if blockers:
        return OVERALL_REVISION_REQUIRED
    missing = _collect_claims(equation, output, applicability, required_inputs, evidence, validation, key="missing")
    if missing:
        return OVERALL_MORE_INFORMATION_REQUIRED
    if any(section.get("status") == STATUS_SUPPORTED_WITH_LIMITATIONS for section in (equation, output, required_inputs, validation)) or any(
        status == STATUS_SUPPORTED_WITH_LIMITATIONS
        for status in (
            applicability["condition_status"],
            evidence["evidence_status"],
        )
    ):
        return OVERALL_VERIFIED_WITH_LIMITATIONS
    return OVERALL_VERIFIED_FOR_PROPOSAL_REVIEW


def build_verification_result(packet: dict[str, Any]) -> dict[str, Any]:
    proposal = packet["implementation_proposal"]
    safety = check_packet_safety(packet)
    equation = check_equation_identity(packet)
    output = check_output_quantity(packet)
    measurement = check_measurement_vs_prediction(packet)
    variable_defs = check_variable_definitions(packet)
    units = check_units_and_dimensions(packet)
    applicability = check_applicability(packet)
    required_inputs = check_required_inputs(packet)
    assumptions = check_assumptions_and_conditions(packet)
    steps = check_implementation_steps(packet)
    numerical = check_numerical_method(packet)
    evidence = check_evidence_and_provenance(packet)
    validation = check_validation_plan(packet)

    overall_status = _overall_status(safety, equation, output, applicability, required_inputs, evidence, validation, proposal)
    suitability_status = _suitability_status(output, applicability, measurement, proposal)
    readiness_status = _readiness_status(required_inputs, steps, safety, proposal)

    supported_claims = _collect_claims(equation, output, measurement, variable_defs, applicability, required_inputs, steps, numerical, evidence, validation, key="supported")
    supported_with_limitations_claims = _collect_claims(variable_defs, units, numerical, validation, key="limitations")
    unsupported_claims = _collect_claims(output, measurement, variable_defs, applicability, required_inputs, steps, evidence, key="unsupported")
    contradicted_claims = _collect_claims(equation, output, measurement, applicability, required_inputs, steps, evidence, key="contradicted")
    insufficient_information_claims = _collect_claims(equation, output, variable_defs, applicability, required_inputs, evidence, validation, key="missing")
    blocking_issues = safety["blockers"] + _blocking_claims_from_sections(
        equation,
        output,
        measurement,
        variable_defs,
        applicability,
        required_inputs,
        steps,
        evidence,
        validation,
    )
    if proposal.get("recommendation_state") == "NO_APPROVED_MODEL":
        blocking_issues.append(
            {
                "category": "governance_availability",
                "text": "No Controller-approved active engineering model is available for real governed implementation verification.",
                "evidence_ids": [],
                "severity": "blocker",
            }
        )
    nonblocking_warnings = list(dict.fromkeys(
        safety["warnings"]
        + list(proposal.get("required_warnings", []))
        + [item.get("text") for item in supported_with_limitations_claims if item.get("text")]
    ))
    missing_information = [item.get("text") for item in insufficient_information_claims if item.get("text")]
    requested_revisions = [
        "Resolve output-quantity mismatches before presenting implementation guidance.",
        "Provide grounded missing inputs, assumptions, or boundary conditions rather than inferring them silently.",
        "Strengthen unit, dimensional, and numerical evidence before claiming implementation readiness.",
    ]
    if proposal.get("recommendation_state") == "NO_APPROVED_MODEL":
        requested_revisions = ["Wait for Controller-approved active knowledge before implementation verification can proceed meaningfully."]

    result = EngineeringImplementationVerificationResult(
        verification_result_id=generate_verification_result_id(packet.get("packet_id", ""), overall_status),
        verification_packet_id=packet.get("packet_id", ""),
        implementation_proposal_id=proposal.get("proposal_id", ""),
        engineering_request_id=proposal.get("request_id", ""),
        retrieval_result_id=packet.get("retrieval_result", {}).get("result_id", ""),
        support_bundle_ids=[item.get("bundle_id") for item in packet.get("support_bundles", []) if item.get("bundle_id")],
        governed_graph_version=packet.get("retrieval_result", {}).get("graph_version"),
        verifier_identity=VERIFIER_IDENTITY,
        verifier_version=VERIFIER_VERSION,
        created_at=_now_timestamp(),
        deterministic_signature=_signature(
            {
                "packet_id": packet.get("packet_id"),
                "proposal_id": proposal.get("proposal_id"),
                "overall_status": overall_status,
                "support_bundle_ids": [item.get("bundle_id") for item in packet.get("support_bundles", []) if item.get("bundle_id")],
            }
        ),
        overall_status=overall_status,
        suitability_status=suitability_status,
        implementation_readiness=readiness_status,
        equation_identity_status=equation["status"],
        output_quantity_status=measurement["status"] if measurement["status"] == STATUS_NOT_APPLICABLE else output["status"],
        variable_definition_status=variable_defs["status"],
        unit_status=units["unit_status"],
        dimensional_status=units["dimensional_status"],
        material_applicability_status=applicability["material_status"],
        regime_applicability_status=applicability["regime_status"],
        condition_status=applicability["condition_status"],
        required_input_status=required_inputs["status"],
        assumptions_status=assumptions["assumptions_status"],
        boundary_condition_status=assumptions["boundary_status"],
        numerical_method_status=numerical["status"],
        implementation_step_status=steps["status"],
        evidence_status=evidence["evidence_status"],
        provenance_status=evidence["provenance_status"],
        validation_plan_status=validation["status"],
        supported_claims=supported_claims,
        supported_with_limitations_claims=supported_with_limitations_claims,
        unsupported_claims=unsupported_claims,
        contradicted_claims=contradicted_claims,
        insufficient_information_claims=insufficient_information_claims,
        blocking_issues=blocking_issues,
        nonblocking_warnings=nonblocking_warnings,
        missing_information=missing_information,
        requested_revisions=requested_revisions,
        suitability_conditions=[item.get("label") or item.get("description") or item.get("text") for item in proposal.get("validity_conditions", [])],
        invalidity_conditions=[item.get("label") or item.get("description") or item.get("text") for item in proposal.get("invalidity_conditions", [])],
        required_user_follow_up=list(dict.fromkeys(proposal.get("questions_for_user", []))),
        evidence_references=list(packet.get("evidence_references", [])),
        graph_references=list(packet.get("graph_references", [])),
        traceability=dict(packet.get("traceability", {})),
        synthetic_evaluation=bool(packet.get("synthetic_evaluation", False)),
        authoritative=False,
        executable=False,
        schema_version=RESULT_SCHEMA_VERSION,
    )
    return model_to_dict(result)


def render_verification_markdown(result: dict[str, Any]) -> str:
    lines = []
    if result.get("synthetic_evaluation"):
        lines.extend(["# SYNTHETIC EVALUATION ONLY", ""])
    lines.extend(
        [
            "# Engineering Implementation Verification Result",
            "",
            "## Overall status",
            result.get("overall_status", ""),
            "",
            "## Suitability",
            result.get("suitability_status", ""),
            "",
            "## Implementation readiness",
            result.get("implementation_readiness", ""),
        ]
    )
    if result.get("blocking_issues"):
        lines.extend(["", "## Blocking issues"] + [f"- {item.get('text')}" for item in result["blocking_issues"]])
    if result.get("nonblocking_warnings"):
        lines.extend(["", "## Nonblocking warnings"] + [f"- {item}" for item in result["nonblocking_warnings"]])
    if result.get("requested_revisions"):
        lines.extend(["", "## Requested revisions"] + [f"- {item}" for item in result["requested_revisions"]])
    return "\n".join(lines)
