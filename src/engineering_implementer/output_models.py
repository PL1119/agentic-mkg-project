"""Output models for the Phase 3C1 engineering implementer."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any

from .constants import PROPOSAL_SCHEMA_VERSION


def _stable_hash(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:12]


def generate_proposal_id(request_id: str, recommendation_state: str, model_ids: list[str]) -> str:
    return f"engr_impl_{_stable_hash([request_id, recommendation_state, model_ids])}"


@dataclass(slots=True)
class SupportAnnotation:
    label: str
    supporting_evidence_ids: list[str] = field(default_factory=list)
    rationale: str | None = None
    confidence: float | None = None
    warning: str | None = None


@dataclass(slots=True)
class InterpretedIntent:
    primary_intent: str
    secondary_intents: list[str] = field(default_factory=list)
    rationale: str = ""
    prediction_requested: bool = False
    measurement_requested: bool = False
    implementation_requested: bool = False
    comparison_requested: bool = False


@dataclass(slots=True)
class ImplementationStatement:
    statement_id: str
    category: str
    text: str
    support: str
    evidence_ids: list[str] = field(default_factory=list)
    rationale: str | None = None
    confidence: float | None = None
    warning: str | None = None


@dataclass(slots=True)
class EngineeringImplementationProposal:
    proposal_id: str
    request_id: str
    original_query: str
    interpreted_intent: dict[str, Any]
    requested_quantity_or_objective: str | None
    selected_model_ids: list[str] = field(default_factory=list)
    alternative_model_ids: list[str] = field(default_factory=list)
    recommendation_state: str = ""
    recommendation_reasoning: list[str] = field(default_factory=list)
    selected_model: dict[str, Any] | None = None
    alternative_models: list[dict[str, Any]] = field(default_factory=list)
    equation: str | None = None
    equation_purpose: str | None = None
    predicted_output: str | None = None
    required_inputs: list[dict[str, Any]] = field(default_factory=list)
    known_inputs_supplied: list[dict[str, Any]] = field(default_factory=list)
    missing_required_inputs: list[dict[str, Any]] = field(default_factory=list)
    variable_definitions: list[dict[str, Any]] = field(default_factory=list)
    parameter_definitions: list[dict[str, Any]] = field(default_factory=list)
    supported_units: list[str] = field(default_factory=list)
    assumptions: list[dict[str, Any]] = field(default_factory=list)
    initial_conditions: list[dict[str, Any]] = field(default_factory=list)
    boundary_conditions: list[dict[str, Any]] = field(default_factory=list)
    material_applicability: list[dict[str, Any]] = field(default_factory=list)
    process_or_regime_applicability: list[str] = field(default_factory=list)
    operating_condition_applicability: list[dict[str, Any]] = field(default_factory=list)
    validity_conditions: list[dict[str, Any]] = field(default_factory=list)
    invalidity_conditions: list[dict[str, Any]] = field(default_factory=list)
    ordered_implementation_steps: list[dict[str, Any]] = field(default_factory=list)
    numerical_considerations: list[str] = field(default_factory=list)
    calibration_requirements: list[str] = field(default_factory=list)
    validation_checks: list[str] = field(default_factory=list)
    expected_outputs: list[dict[str, Any]] = field(default_factory=list)
    evidence_references: list[dict[str, Any]] = field(default_factory=list)
    provenance: dict[str, Any] = field(default_factory=dict)
    verification_summary: dict[str, Any] = field(default_factory=dict)
    governance_summary: dict[str, Any] = field(default_factory=dict)
    approved_limitations: list[str] = field(default_factory=list)
    required_warnings: list[str] = field(default_factory=list)
    confidence_or_support_summary: str = ""
    pending_information_note: str | None = None
    questions_for_user: list[str] = field(default_factory=list)
    unresolved_gaps: list[str] = field(default_factory=list)
    implementation_statements: list[dict[str, Any]] = field(default_factory=list)
    executable: bool = False
    authoritative: bool = False
    synthetic_evaluation: bool = False
    deterministic_signature: str = ""
    schema_version: str = PROPOSAL_SCHEMA_VERSION
