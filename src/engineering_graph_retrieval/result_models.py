"""Typed result contracts for engineering graph retrieval."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .constants import (
    COMPARISON_RESULT_SCHEMA_VERSION,
    RETRIEVAL_CANDIDATE_SCHEMA_VERSION,
    RETRIEVAL_RESULT_SCHEMA_VERSION,
    SUPPORT_BUNDLE_SCHEMA_VERSION,
)


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class ApplicabilityClass(StringEnum):
    APPLICABLE = "applicable"
    POTENTIALLY_APPLICABLE = "potentially_applicable"
    NOT_APPLICABLE = "not_applicable"
    INSUFFICIENT_INFORMATION = "insufficient_information"


def _stable_hash(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:12]


@dataclass(slots=True)
class RetrievalCandidate:
    candidate_id: str
    candidate_node_id: str
    candidate_record_id: str
    candidate_name: str
    total_score: float
    component_scores: dict[str, float] = field(default_factory=dict)
    matched_fields: dict[str, list[str]] = field(default_factory=dict)
    unmatched_query_constraints: list[str] = field(default_factory=list)
    disqualifying_conditions: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    ranking_explanation: str = ""
    governance_summary: dict[str, Any] = field(default_factory=dict)
    verification_summary: dict[str, Any] = field(default_factory=dict)
    applicability_classification: str = ApplicabilityClass.INSUFFICIENT_INFORMATION.value
    schema_version: str = RETRIEVAL_CANDIDATE_SCHEMA_VERSION


@dataclass(slots=True)
class EngineeringSupportBundle:
    bundle_id: str
    query_id: str
    candidate_node_id: str
    candidate_record_id: str
    candidate_name: str
    equation: str | None
    model_family: str | None
    purpose: str | None
    physical_meaning: str | None
    target_quantities: list[str] = field(default_factory=list)
    required_inputs: list[dict[str, Any]] = field(default_factory=list)
    outputs: list[dict[str, Any]] = field(default_factory=list)
    variables: list[dict[str, Any]] = field(default_factory=list)
    parameters: list[dict[str, Any]] = field(default_factory=list)
    units: list[str] = field(default_factory=list)
    assumptions: list[dict[str, Any]] = field(default_factory=list)
    initial_conditions: list[dict[str, Any]] = field(default_factory=list)
    boundary_conditions: list[dict[str, Any]] = field(default_factory=list)
    applicable_materials: list[dict[str, Any]] = field(default_factory=list)
    applicable_regimes: list[str] = field(default_factory=list)
    validity_conditions: list[dict[str, Any]] = field(default_factory=list)
    validity_ranges: list[dict[str, Any]] = field(default_factory=list)
    invalidity_conditions: list[dict[str, Any]] = field(default_factory=list)
    calibration_requirements: list[str] = field(default_factory=list)
    implementation_procedure: list[dict[str, Any]] = field(default_factory=list)
    numerical_considerations: list[str] = field(default_factory=list)
    alternatives: list[dict[str, Any]] = field(default_factory=list)
    applicability_judgment: dict[str, Any] = field(default_factory=dict)
    missing_information: list[str] = field(default_factory=list)
    approved_limitations: list[str] = field(default_factory=list)
    required_warnings: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    verification_summary: dict[str, Any] = field(default_factory=dict)
    governance_summary: dict[str, Any] = field(default_factory=dict)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    provenance: dict[str, Any] = field(default_factory=dict)
    traceability: dict[str, Any] = field(default_factory=dict)
    score_breakdown: dict[str, Any] = field(default_factory=dict)
    graph_nodes: list[dict[str, Any]] = field(default_factory=list)
    graph_edges: list[dict[str, Any]] = field(default_factory=list)
    schema_version: str = SUPPORT_BUNDLE_SCHEMA_VERSION


@dataclass(slots=True)
class EngineeringRetrievalResult:
    result_id: str
    query: dict[str, Any]
    graph_version: str | None
    retrieval_mode: str
    eligible_candidate_count: int
    candidates: list[RetrievalCandidate] = field(default_factory=list)
    support_bundles: list[EngineeringSupportBundle] = field(default_factory=list)
    pending_matches: list[dict[str, Any]] = field(default_factory=list)
    unresolved_query_requirements: list[str] = field(default_factory=list)
    global_warnings: list[str] = field(default_factory=list)
    retrieval_explanation: str = ""
    timing: dict[str, float] = field(default_factory=dict)
    deterministic_run_signature: str = ""
    schema_version: str = RETRIEVAL_RESULT_SCHEMA_VERSION


@dataclass(slots=True)
class ComparisonResult:
    comparison_id: str
    query_id: str
    graph_version: str | None
    retrieval_mode: str
    engineering_summary: dict[str, Any] = field(default_factory=dict)
    legacy_summary: dict[str, Any] = field(default_factory=dict)
    comparison_metrics: dict[str, Any] = field(default_factory=dict)
    schema_version: str = COMPARISON_RESULT_SCHEMA_VERSION


def generate_bundle_id(query_id: str, candidate_node_id: str) -> str:
    return f"engr_bundle_{_stable_hash([query_id, candidate_node_id])}"


def generate_result_id(query_id: str, retrieval_mode: str, graph_version: str | None) -> str:
    return f"engr_result_{_stable_hash([query_id, retrieval_mode, graph_version or 'none'])}"


def generate_comparison_id(query_id: str, retrieval_mode: str, graph_version: str | None) -> str:
    return f"engr_compare_{_stable_hash([query_id, retrieval_mode, graph_version or 'none'])}"
