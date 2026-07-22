"""Typed models for Phase 3A3 Verifier outputs."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from src.engineering_knowledge import VerificationStatus
from src.engineering_knowledge_builder.output_models import FieldSupportAnnotation

from .constants import (
    ASSESSMENT_MODE,
    VERIFIER_IDENTITY,
    VERIFIER_OUTPUT_SCHEMA_VERSION,
    VERIFIER_VERSION,
)


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class VerificationCategory(StringEnum):
    TRANSCRIPTION = "TRANSCRIPTION"
    VARIABLE_DEFINITION = "VARIABLE_DEFINITION"
    UNIT = "UNIT"
    DIMENSIONAL = "DIMENSIONAL"
    ASSUMPTION = "ASSUMPTION"
    INITIAL_CONDITION = "INITIAL_CONDITION"
    BOUNDARY_CONDITION = "BOUNDARY_CONDITION"
    MATERIAL_APPLICABILITY = "MATERIAL_APPLICABILITY"
    REGIME_APPLICABILITY = "REGIME_APPLICABILITY"
    VALIDITY_RANGE = "VALIDITY_RANGE"
    INVALIDITY = "INVALIDITY"
    IMPLEMENTATION = "IMPLEMENTATION"
    NUMERICAL = "NUMERICAL"
    EVIDENCE = "EVIDENCE"
    INFERENCE = "INFERENCE"


class CategoryStatus(StringEnum):
    SUPPORTED = "supported"
    SUPPORTED_WITH_LIMITATIONS = "supported_with_limitations"
    UNSUPPORTED = "unsupported"
    CONTRADICTED = "contradicted"
    INSUFFICIENT_INFORMATION = "insufficient_information"
    NOT_APPLICABLE = "not_applicable"
    NOT_CHECKED = "not_checked"


class Severity(StringEnum):
    INFORMATIONAL = "informational"
    MINOR = "minor"
    MAJOR = "major"
    CRITICAL = "critical"


class RecommendedLifecycleStatus(StringEnum):
    PROPOSED = "proposed"
    UNDER_REVIEW = "under_review"
    VERIFIED = "verified"
    VERIFIED_WITH_LIMITATIONS = "verified_with_limitations"
    CONTESTED = "contested"
    REJECTED = "rejected"


@dataclass(slots=True)
class VerificationCheckResult:
    category: VerificationCategory
    status: CategoryStatus
    summary: str
    findings: list[str] = field(default_factory=list)
    evidence_ids: list[str] = field(default_factory=list)
    affected_fields: list[str] = field(default_factory=list)
    severity: Severity = Severity.INFORMATIONAL
    confidence: str = "moderate"
    required_follow_up: list[str] = field(default_factory=list)
    verifier_notes: list[str] = field(default_factory=list)
    review_mode: str = ASSESSMENT_MODE


@dataclass(slots=True)
class EngineeringKnowledgeVerificationResult:
    verification_id: str
    subject_record_id: str
    verifier: str = VERIFIER_IDENTITY
    verification_categories: list[str] = field(default_factory=list)
    overall_status: VerificationStatus = VerificationStatus.UNVERIFIED
    findings: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    evidence: list[str] = field(default_factory=list)
    timestamp: str = ""
    rationale: str | None = None
    source_proposal_id: str | None = None
    verifier_packet_id: str | None = None
    verifier_identity: str = VERIFIER_IDENTITY
    verifier_version: str = VERIFIER_VERSION
    category_results: list[VerificationCheckResult] = field(default_factory=list)
    overall_summary: str = ""
    supported_claims: list[str] = field(default_factory=list)
    unsupported_claims: list[str] = field(default_factory=list)
    contradicted_claims: list[str] = field(default_factory=list)
    missing_information: list[str] = field(default_factory=list)
    requested_revisions: list[str] = field(default_factory=list)
    recommended_lifecycle_status: RecommendedLifecycleStatus = RecommendedLifecycleStatus.UNDER_REVIEW
    schema_version: str = VERIFIER_OUTPUT_SCHEMA_VERSION
    authoritative: bool = False
    assessment_mode: str = ASSESSMENT_MODE


@dataclass(slots=True)
class ReviewedProposal:
    proposal_id: str
    original_proposal_id: str
    subject_record_id: str
    source_builder_packet_id: str
    verification_result_id: str
    verifier_recommendation: str
    requested_revisions: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    review_status: str = "reviewed_non_authoritative"
    evidence_references: list[str] = field(default_factory=list)
    authoritative: bool = False
    original_proposal: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class VerifierRejectedOutput:
    verifier_packet_id: str
    reason: str
    details: list[str] = field(default_factory=list)
    raw_output_path: str | None = None


@dataclass(slots=True)
class VerifierOutput:
    verifier_packet_id: str
    verifier_identity: str = VERIFIER_IDENTITY
    verifier_version: str = VERIFIER_VERSION
    assessment_mode: str = ASSESSMENT_MODE
    verification_result: EngineeringKnowledgeVerificationResult | None = None
    deterministic_failures: list[str] = field(default_factory=list)
    authoritative: bool = False
    schema_version: str = VERIFIER_OUTPUT_SCHEMA_VERSION


@dataclass(slots=True)
class ParsedVerifierOutput:
    verifier_packet_id: str
    verification_result: EngineeringKnowledgeVerificationResult | None = None
    deterministic_failures: list[str] = field(default_factory=list)
    rejected_outputs: list[VerifierRejectedOutput] = field(default_factory=list)
    parser_errors: list[str] = field(default_factory=list)
    raw_output_path: str | None = None
    field_support_annotations: list[FieldSupportAnnotation] = field(default_factory=list)
