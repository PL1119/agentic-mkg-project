"""Typed models for Phase 3B4 promotion audit and decisions."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .constants import (
    AUDIT_SCHEMA_VERSION,
    CORRECTION_SCHEMA_VERSION,
    EVIDENCE_GAP_SCHEMA_VERSION,
    PROMOTION_DECISION_SCHEMA_VERSION,
    PROMOTION_PLAN_SCHEMA_VERSION,
    PROMOTION_RESULT_SCHEMA_VERSION,
    READINESS_SCHEMA_VERSION,
    REVIEW_PACKET_SCHEMA_VERSION,
)


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class HoldReasonCategory(StringEnum):
    MISSING_INVALIDITY_INFORMATION = "MISSING_INVALIDITY_INFORMATION"
    MISSING_VALIDITY_RANGE = "MISSING_VALIDITY_RANGE"
    MISSING_UNITS = "MISSING_UNITS"
    MISSING_VARIABLE_DEFINITION = "MISSING_VARIABLE_DEFINITION"
    MISSING_PARAMETER_DEFINITION = "MISSING_PARAMETER_DEFINITION"
    MISSING_APPLICABILITY_EVIDENCE = "MISSING_APPLICABILITY_EVIDENCE"
    MISSING_IMPLEMENTATION_DETAIL = "MISSING_IMPLEMENTATION_DETAIL"
    INSUFFICIENT_PROVENANCE = "INSUFFICIENT_PROVENANCE"
    INSUFFICIENT_EVIDENCE = "INSUFFICIENT_EVIDENCE"
    INFERRED_FIELD_TOO_STRONG = "INFERRED_FIELD_TOO_STRONG"
    TRANSCRIPTION_UNCERTAINTY = "TRANSCRIPTION_UNCERTAINTY"
    DIMENSIONAL_UNCERTAINTY = "DIMENSIONAL_UNCERTAINTY"
    CONTRADICTION = "CONTRADICTION"
    DUPLICATE_OR_OVERLAPPING_RECORD = "DUPLICATE_OR_OVERLAPPING_RECORD"
    GOVERNANCE_POLICY_UNRESOLVED = "GOVERNANCE_POLICY_UNRESOLVED"
    OTHER = "OTHER"


class ReadinessClass(StringEnum):
    READY_FOR_HUMAN_APPROVAL = "READY_FOR_HUMAN_APPROVAL"
    READY_WITH_LIMITATIONS = "READY_WITH_LIMITATIONS"
    REVISION_REQUIRED = "REVISION_REQUIRED"
    MORE_EVIDENCE_REQUIRED = "MORE_EVIDENCE_REQUIRED"
    REJECT_RECOMMENDED = "REJECT_RECOMMENDED"
    DUPLICATE_REVIEW_REQUIRED = "DUPLICATE_REVIEW_REQUIRED"


class RecommendedAction(StringEnum):
    APPROVE = "APPROVE"
    APPROVE_WITH_LIMITATIONS = "APPROVE_WITH_LIMITATIONS"
    REQUEST_REVISION = "REQUEST_REVISION"
    HOLD_FOR_MORE_EVIDENCE = "HOLD_FOR_MORE_EVIDENCE"
    REJECT = "REJECT"
    DUPLICATE = "DUPLICATE"


class PromotionDecisionKind(StringEnum):
    APPROVE = "APPROVE"
    APPROVE_WITH_LIMITATIONS = "APPROVE_WITH_LIMITATIONS"
    REQUEST_REVISION = "REQUEST_REVISION"
    HOLD_FOR_MORE_EVIDENCE = "HOLD_FOR_MORE_EVIDENCE"
    REJECT = "REJECT"
    DUPLICATE = "DUPLICATE"


class CorrectionType(StringEnum):
    TRANSCRIPTION_CORRECTION = "TRANSCRIPTION_CORRECTION"
    PROVENANCE_LINK_CORRECTION = "PROVENANCE_LINK_CORRECTION"
    VARIABLE_DEFINITION_LINK = "VARIABLE_DEFINITION_LINK"
    UNIT_LINK_CORRECTION = "UNIT_LINK_CORRECTION"
    FIELD_SUPPORT_DOWNGRADE = "FIELD_SUPPORT_DOWNGRADE"
    LIMITATION_ADDITION = "LIMITATION_ADDITION"


@dataclass(slots=True)
class EvidenceGap:
    category: str
    detail: str
    blocking: bool
    source: str
    affects_fields: list[str] = field(default_factory=list)
    present_but_unlinked: bool = False
    policy_gap: bool = False
    schema_version: str = EVIDENCE_GAP_SCHEMA_VERSION


@dataclass(slots=True)
class PromotionReadinessAssessment:
    proposal_id: str
    record_id: str
    scientific_completeness: str
    evidence_completeness: str
    provenance_completeness: str
    transcription_status: str
    variable_definition_status: str
    unit_status: str
    dimensional_status: str
    assumption_status: str
    applicability_status: str
    validity_status: str
    invalidity_status: str
    implementation_status: str
    verification_status: str
    governance_status: str
    blocking_gaps: list[dict[str, Any]] = field(default_factory=list)
    non_blocking_limitations: list[dict[str, Any]] = field(default_factory=list)
    readiness_class: str = ReadinessClass.MORE_EVIDENCE_REQUIRED.value
    readiness_score: int = 0
    score_breakdown: dict[str, int] = field(default_factory=dict)
    recommended_action: str = RecommendedAction.HOLD_FOR_MORE_EVIDENCE.value
    requires_human_review: bool = True
    schema_version: str = READINESS_SCHEMA_VERSION


@dataclass(slots=True)
class PromotionDecision:
    promotion_decision_id: str
    proposal_id: str
    record_id: str
    reviewer: str
    reviewer_role: str
    decision: str
    approved_with_limitations: bool = False
    accepted_limitations: list[str] = field(default_factory=list)
    required_warnings: list[str] = field(default_factory=list)
    required_record_corrections: list[dict[str, Any]] = field(default_factory=list)
    rationale: str = ""
    supporting_verification_ids: list[str] = field(default_factory=list)
    supporting_evidence_ids: list[str] = field(default_factory=list)
    source_controller_decision_id: str = ""
    timestamp: str = ""
    schema_version: str = PROMOTION_DECISION_SCHEMA_VERSION


@dataclass(slots=True)
class RecordCorrection:
    correction_id: str
    proposal_id: str
    record_id: str
    affected_field: str
    original_value: Any
    corrected_value: Any
    correction_type: str
    evidence_ids: list[str] = field(default_factory=list)
    reason: str = ""
    reviewer: str = ""
    timestamp: str = ""
    changes_scientific_meaning: bool = False
    schema_version: str = CORRECTION_SCHEMA_VERSION


@dataclass(slots=True)
class GraphPromotionPlan:
    promotion_plan_id: str
    base_graph_version: str | None
    source_proposal_id: str
    source_controller_decision_id: str
    promotion_decision_id: str
    record_id: str
    record_corrections: list[dict[str, Any]] = field(default_factory=list)
    nodes_to_add: list[dict[str, Any]] = field(default_factory=list)
    edges_to_add: list[dict[str, Any]] = field(default_factory=list)
    nodes_to_update_or_deprecate: list[str] = field(default_factory=list)
    duplicate_candidates: list[dict[str, Any]] = field(default_factory=list)
    conflicts: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    required_limitations: list[str] = field(default_factory=list)
    required_retrieval_warnings: list[str] = field(default_factory=list)
    required_answer_warnings: list[str] = field(default_factory=list)
    eligible_for_apply: bool = False
    deterministic_plan_signature: str = ""
    materialization_change_plan: dict[str, Any] = field(default_factory=dict)
    schema_version: str = PROMOTION_PLAN_SCHEMA_VERSION


@dataclass(slots=True)
class PromotionResult:
    mode: str
    proposals_audited: int
    review_packets_generated: int
    explicit_decisions_loaded: int
    graph_plans_created: int
    graph_plans_applied: int
    graph_version_created: str | None = None
    promoted_record_ids: list[str] = field(default_factory=list)
    approved_with_limitations_record_ids: list[str] = field(default_factory=list)
    diagnostics: dict[str, Any] = field(default_factory=dict)
    schema_version: str = PROMOTION_RESULT_SCHEMA_VERSION


@dataclass(slots=True)
class ReviewPacket:
    proposal_id: str
    record_id: str
    review_packet_id: str
    packet: dict[str, Any]
    markdown: str
    schema_version: str = REVIEW_PACKET_SCHEMA_VERSION


@dataclass(slots=True)
class PromotionAuditRecord:
    proposal_id: str
    record_id: str
    paper_id: str
    page: int | None
    section_name: str | None
    chunk_id: str | None
    equation_or_model_name: str
    equation_text: str | None
    purpose: str | None
    physical_meaning: str | None
    inputs: list[dict[str, Any]] = field(default_factory=list)
    outputs: list[dict[str, Any]] = field(default_factory=list)
    variables: list[dict[str, Any]] = field(default_factory=list)
    parameters: list[dict[str, Any]] = field(default_factory=list)
    assumptions: list[dict[str, Any]] = field(default_factory=list)
    initial_conditions: list[dict[str, Any]] = field(default_factory=list)
    boundary_conditions: list[dict[str, Any]] = field(default_factory=list)
    applicable_materials: list[Any] = field(default_factory=list)
    applicable_regimes: list[str] = field(default_factory=list)
    validity_conditions: list[dict[str, Any]] = field(default_factory=list)
    invalidity_conditions: list[dict[str, Any]] = field(default_factory=list)
    implementation_procedure: list[dict[str, Any]] = field(default_factory=list)
    numerical_considerations: list[str] = field(default_factory=list)
    evidence_coverage: dict[str, Any] = field(default_factory=dict)
    provenance_completeness: dict[str, Any] = field(default_factory=dict)
    field_support_summary: dict[str, list[str]] = field(default_factory=dict)
    verifier_status_by_category: dict[str, str] = field(default_factory=dict)
    controller_decision: str = ""
    controller_reasoning_summary: str = ""
    controller_requested_revisions: list[str] = field(default_factory=list)
    linked_artifacts: dict[str, Any] = field(default_factory=dict)
    schema_version: str = AUDIT_SCHEMA_VERSION
