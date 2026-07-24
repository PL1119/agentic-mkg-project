"""Typed models for Phase 3B5 evidence repair."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .constants import (
    HUMAN_APPROVAL_SCHEMA_VERSION,
    READINESS_SCHEMA_VERSION,
    REPAIRED_RECORD_SCHEMA_VERSION,
    REPAIR_PACKET_SCHEMA_VERSION,
    REVIEW_PACKET_SCHEMA_VERSION,
)


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class SupportLabel(StringEnum):
    DIRECT = "DIRECT"
    PARAPHRASED = "PARAPHRASED"
    INFERRED = "INFERRED"
    UNKNOWN = "UNKNOWN"
    NOT_APPLICABLE = "NOT_APPLICABLE"


class RepairStatus(StringEnum):
    PARTIALLY_REPAIRED = "PARTIALLY_REPAIRED"
    READY_FOR_HUMAN_REVIEW = "READY_FOR_HUMAN_REVIEW"
    MORE_EVIDENCE_REQUIRED = "MORE_EVIDENCE_REQUIRED"
    OUT_OF_SCOPE = "OUT_OF_SCOPE"


class ReadinessOutcome(StringEnum):
    READY_FOR_HUMAN_REVIEW = "READY_FOR_HUMAN_REVIEW"
    PARTIALLY_REPAIRED = "PARTIALLY_REPAIRED"
    MORE_EVIDENCE_REQUIRED = "MORE_EVIDENCE_REQUIRED"
    NOT_A_VALID_ENGINEERING_MODEL = "NOT_A_VALID_ENGINEERING_MODEL"
    OUT_OF_SCOPE = "OUT_OF_SCOPE"


class HumanDecision(StringEnum):
    APPROVE_FOR_PROMOTION = "APPROVE_FOR_PROMOTION"
    APPROVE_WITH_LIMITATIONS = "APPROVE_WITH_LIMITATIONS"
    REQUEST_REVISION = "REQUEST_REVISION"
    HOLD_FOR_MORE_EVIDENCE = "HOLD_FOR_MORE_EVIDENCE"
    REJECT_AS_ENGINEERING_MODEL = "REJECT_AS_ENGINEERING_MODEL"
    OUT_OF_SCOPE = "OUT_OF_SCOPE"


@dataclass(slots=True)
class SupportAnnotation:
    field_path: str
    label: SupportLabel
    evidence_ids: list[str] = field(default_factory=list)
    paper_id: str | None = None
    page: int | None = None
    section_id: str | None = None
    section_name: str | None = None
    source_artifact: str | None = None
    supporting_text: str | None = None
    bounded_excerpt: str | None = None
    rationale: str | None = None
    confidence: str | None = None
    warning: str | None = None


@dataclass(slots=True)
class SourceArtifactReference:
    source_type: str
    artifact_path: str
    paper_id: str
    page: int | None = None
    section_id: str | None = None
    section_name: str | None = None
    chunk_id: str | None = None
    evidence_id: str | None = None
    text: str | None = None


@dataclass(slots=True)
class EvidenceRepairPacket:
    repair_packet_id: str
    candidate_record_id: str
    candidate_name: str
    source_record_id: str
    source_proposal_id: str
    source_verification_result_id: str
    source_controller_decision_id: str
    source_review_packet: str
    paper_id: str
    source_file: str
    pages: list[int] = field(default_factory=list)
    section_ids: list[str] = field(default_factory=list)
    section_names: list[str] = field(default_factory=list)
    chunk_ids: list[str] = field(default_factory=list)
    equation_ids: list[str] = field(default_factory=list)
    page_image_references: list[str] = field(default_factory=list)
    current_record: dict[str, Any] = field(default_factory=dict)
    current_findings: list[str] = field(default_factory=list)
    blocking_gaps: list[str] = field(default_factory=list)
    non_blocking_gaps: list[str] = field(default_factory=list)
    source_evidence: list[SourceArtifactReference] = field(default_factory=list)
    source_variable_definitions: list[SourceArtifactReference] = field(default_factory=list)
    source_assumptions: list[SourceArtifactReference] = field(default_factory=list)
    source_applicability_statements: list[SourceArtifactReference] = field(default_factory=list)
    source_invalidity_statements: list[SourceArtifactReference] = field(default_factory=list)
    source_implementation_statements: list[SourceArtifactReference] = field(default_factory=list)
    schema_version: str = REPAIR_PACKET_SCHEMA_VERSION


@dataclass(slots=True)
class RepairedEngineeringKnowledgeRecord:
    repaired_record_id: str
    source_record_id: str
    repair_packet_id: str
    repair_status: RepairStatus
    repaired_record: dict[str, Any]
    current_record: dict[str, Any]
    repaired_fields: list[str] = field(default_factory=list)
    unchanged_fields: list[str] = field(default_factory=list)
    unresolved_fields: list[str] = field(default_factory=list)
    direct_support_annotations: list[SupportAnnotation] = field(default_factory=list)
    paraphrased_support_annotations: list[SupportAnnotation] = field(default_factory=list)
    inferred_support_annotations: list[SupportAnnotation] = field(default_factory=list)
    rejected_inferences: list[str] = field(default_factory=list)
    evidence_strength_summary: dict[str, int] = field(default_factory=dict)
    blocking_gaps_remaining: list[str] = field(default_factory=list)
    human_review_required: bool = True
    authoritative: bool = False
    schema_version: str = REPAIRED_RECORD_SCHEMA_VERSION


@dataclass(slots=True)
class CandidateReadinessAssessment:
    candidate_record_id: str
    candidate_name: str
    equation_transcription: SupportLabel
    variable_definitions: SupportLabel
    units: SupportLabel
    inputs_outputs: SupportLabel
    assumptions: SupportLabel
    initial_conditions: SupportLabel
    boundary_conditions: SupportLabel
    material_applicability: SupportLabel
    process_regime_applicability: SupportLabel
    validity_ranges: SupportLabel
    invalidity_conditions: SupportLabel
    implementation_procedure: SupportLabel
    evidence_completeness: SupportLabel
    provenance_completeness: SupportLabel
    verification_completeness: SupportLabel
    blocking_gaps_before: list[str] = field(default_factory=list)
    blocking_gaps_after: list[str] = field(default_factory=list)
    non_blocking_gaps_after: list[str] = field(default_factory=list)
    readiness_outcome: ReadinessOutcome = ReadinessOutcome.MORE_EVIDENCE_REQUIRED
    schema_version: str = READINESS_SCHEMA_VERSION


@dataclass(slots=True)
class HumanApprovalDecisionTemplate:
    reviewer_identity: str
    candidate_record_id: str
    decision: HumanDecision
    rationale: str
    reviewed_evidence_ids: list[str]
    approved_fields: list[str]
    rejected_fields: list[str]
    required_limitations: list[str]
    required_warnings: list[str]
    unresolved_gaps: list[str]
    timestamp: str
    schema_version: str = HUMAN_APPROVAL_SCHEMA_VERSION
    human_confirmation: bool = True


@dataclass(slots=True)
class ReviewPacket:
    review_packet_id: str
    candidate_record_id: str
    candidate_name: str
    packet: dict[str, Any]
    markdown: str
    schema_version: str = REVIEW_PACKET_SCHEMA_VERSION
