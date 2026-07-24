"""Output models for Phase 3C2 implementation verification."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any

from .constants import RESULT_SCHEMA_VERSION, REVISION_REQUEST_SCHEMA_VERSION


def _stable_hash(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:12]


def generate_verification_result_id(packet_id: str, overall_status: str) -> str:
    return f"engr_impl_verify_{_stable_hash([packet_id, overall_status])}"


def generate_revision_request_id(source_verification_result_id: str) -> str:
    return f"engr_impl_revision_{_stable_hash([source_verification_result_id])}"


@dataclass(slots=True)
class EngineeringImplementationVerificationResult:
    verification_result_id: str
    verification_packet_id: str
    implementation_proposal_id: str
    engineering_request_id: str
    retrieval_result_id: str
    support_bundle_ids: list[str] = field(default_factory=list)
    governed_graph_version: str | None = None
    verifier_identity: str = ""
    verifier_version: str = ""
    created_at: str = ""
    deterministic_signature: str = ""
    overall_status: str = ""
    suitability_status: str = ""
    implementation_readiness: str = ""
    equation_identity_status: str = ""
    output_quantity_status: str = ""
    variable_definition_status: str = ""
    unit_status: str = ""
    dimensional_status: str = ""
    material_applicability_status: str = ""
    regime_applicability_status: str = ""
    condition_status: str = ""
    required_input_status: str = ""
    assumptions_status: str = ""
    boundary_condition_status: str = ""
    numerical_method_status: str = ""
    implementation_step_status: str = ""
    evidence_status: str = ""
    provenance_status: str = ""
    validation_plan_status: str = ""
    supported_claims: list[dict[str, Any]] = field(default_factory=list)
    supported_with_limitations_claims: list[dict[str, Any]] = field(default_factory=list)
    unsupported_claims: list[dict[str, Any]] = field(default_factory=list)
    contradicted_claims: list[dict[str, Any]] = field(default_factory=list)
    insufficient_information_claims: list[dict[str, Any]] = field(default_factory=list)
    blocking_issues: list[dict[str, Any]] = field(default_factory=list)
    nonblocking_warnings: list[str] = field(default_factory=list)
    missing_information: list[str] = field(default_factory=list)
    requested_revisions: list[str] = field(default_factory=list)
    suitability_conditions: list[str] = field(default_factory=list)
    invalidity_conditions: list[str] = field(default_factory=list)
    required_user_follow_up: list[str] = field(default_factory=list)
    evidence_references: list[dict[str, Any]] = field(default_factory=list)
    graph_references: list[dict[str, Any]] = field(default_factory=list)
    traceability: dict[str, Any] = field(default_factory=dict)
    synthetic_evaluation: bool = False
    authoritative: bool = False
    executable: bool = False
    schema_version: str = RESULT_SCHEMA_VERSION


@dataclass(slots=True)
class EngineeringImplementationRevisionRequest:
    revision_request_id: str
    source_verification_result_id: str
    source_implementation_proposal_id: str
    blocking_issues: list[dict[str, Any]] = field(default_factory=list)
    fields_requiring_revision: list[str] = field(default_factory=list)
    evidence_required: list[str] = field(default_factory=list)
    user_information_required: list[str] = field(default_factory=list)
    suggested_follow_up_questions: list[str] = field(default_factory=list)
    prohibited_unsupported_changes: list[str] = field(default_factory=list)
    verifier_rationale: list[str] = field(default_factory=list)
    authoritative: bool = False
    schema_version: str = REVISION_REQUEST_SCHEMA_VERSION
