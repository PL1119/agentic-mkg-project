"""Answer models for grounded engineering answer generation."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any

from .constants import (
    ANSWER_SCHEMA_VERSION,
    GROUNDED_CLAIM_SCHEMA_VERSION,
    IMPLEMENTATION_PLAN_SCHEMA_VERSION,
)


def _stable_hash(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:12]


@dataclass(slots=True)
class GroundedClaim:
    claim_id: str
    claim_type: str
    claim_text: str
    normalized_subject: str
    normalized_predicate: str
    normalized_object: str
    support_level: str
    source_bundle_ids: list[str] = field(default_factory=list)
    evidence_ids: list[str] = field(default_factory=list)
    graph_node_ids: list[str] = field(default_factory=list)
    graph_edge_ids: list[str] = field(default_factory=list)
    paper_ids: list[str] = field(default_factory=list)
    pages: list[Any] = field(default_factory=list)
    sections: list[str] = field(default_factory=list)
    chunk_ids: list[str] = field(default_factory=list)
    verification_status: str = ""
    governance_status: str = ""
    direct_or_inferred: str = "direct"
    confidence: float = 0.0
    limitations: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    schema_version: str = GROUNDED_CLAIM_SCHEMA_VERSION


@dataclass(slots=True)
class EngineeringImplementationPlan:
    plan_id: str
    selected_model_id: str
    selected_model_name: str
    objective: str
    required_inputs: list[dict[str, Any]] = field(default_factory=list)
    input_units: list[str] = field(default_factory=list)
    parameters: list[dict[str, Any]] = field(default_factory=list)
    assumptions: list[dict[str, Any]] = field(default_factory=list)
    initial_conditions: list[dict[str, Any]] = field(default_factory=list)
    boundary_conditions: list[dict[str, Any]] = field(default_factory=list)
    ordered_steps: list[dict[str, Any]] = field(default_factory=list)
    intermediate_quantities: list[str] = field(default_factory=list)
    expected_outputs: list[dict[str, Any]] = field(default_factory=list)
    calibration_steps: list[str] = field(default_factory=list)
    numerical_considerations: list[str] = field(default_factory=list)
    validation_checks: list[str] = field(default_factory=list)
    stopping_conditions: list[str] = field(default_factory=list)
    failure_or_invalidity_checks: list[str] = field(default_factory=list)
    missing_prerequisites: list[dict[str, Any]] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    provenance: dict[str, Any] = field(default_factory=dict)
    verification_summary: dict[str, Any] = field(default_factory=dict)
    governance_summary: dict[str, Any] = field(default_factory=dict)
    executable: bool = False
    schema_version: str = IMPLEMENTATION_PLAN_SCHEMA_VERSION


@dataclass(slots=True)
class GroundedEngineeringAnswer:
    answer_id: str
    request_id: str
    original_user_query: str
    outcome: str
    answer_summary: str
    selected_model: dict[str, Any] | None = None
    alternative_models: list[dict[str, Any]] = field(default_factory=list)
    equation: str | None = None
    what_it_predicts: str | None = None
    why_it_is_relevant: str | None = None
    physical_meaning: str | None = None
    applicability_summary: dict[str, Any] = field(default_factory=dict)
    required_inputs: list[dict[str, Any]] = field(default_factory=list)
    known_inputs: list[str] = field(default_factory=list)
    missing_information: list[dict[str, Any]] = field(default_factory=list)
    variables: list[dict[str, Any]] = field(default_factory=list)
    parameters: list[dict[str, Any]] = field(default_factory=list)
    units: list[str] = field(default_factory=list)
    assumptions: list[dict[str, Any]] = field(default_factory=list)
    initial_conditions: list[dict[str, Any]] = field(default_factory=list)
    boundary_conditions: list[dict[str, Any]] = field(default_factory=list)
    validity_conditions: list[dict[str, Any]] = field(default_factory=list)
    invalidity_conditions: list[dict[str, Any]] = field(default_factory=list)
    implementation_plan: dict[str, Any] | None = None
    numerical_considerations: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    grounded_claims: list[GroundedClaim] = field(default_factory=list)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    provenance: dict[str, Any] = field(default_factory=dict)
    verification_summary: dict[str, Any] = field(default_factory=dict)
    governance_summary: dict[str, Any] = field(default_factory=dict)
    graph_version: str | None = None
    retrieval_result_id: str = ""
    support_bundle_ids: list[str] = field(default_factory=list)
    traceability: dict[str, Any] = field(default_factory=dict)
    synthetic_evaluation: bool = False
    deterministic_run_signature: str = ""
    created_at: str = ""
    schema_version: str = ANSWER_SCHEMA_VERSION


def generate_answer_id(request_id: str, retrieval_result_id: str, outcome: str) -> str:
    return f"engr_answer_{_stable_hash([request_id, retrieval_result_id, outcome])}"


def generate_claim_id(claim_type: str, subject: str, predicate: str, obj: str, bundle_ids: list[str]) -> str:
    return f"engr_claim_{_stable_hash([claim_type, subject, predicate, obj, bundle_ids])}"


def generate_plan_id(selected_model_id: str, request_id: str) -> str:
    return f"engr_plan_{_stable_hash([selected_model_id, request_id])}"
