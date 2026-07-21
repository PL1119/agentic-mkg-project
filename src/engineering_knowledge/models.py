"""Typed models for the parallel engineering knowledge prototype."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


SCHEMA_VERSION = "phase3a1.v1"


class StringEnum(str, Enum):
    """Enum that serializes as its string value."""

    def __str__(self) -> str:
        return self.value


class ExtractionStatus(StringEnum):
    EXTRACTED = "extracted"
    PROPOSED = "proposed"
    UNDER_REVIEW = "under_review"


class VerificationStatus(StringEnum):
    UNVERIFIED = "unverified"
    VERIFIED = "verified"
    VERIFIED_WITH_LIMITATIONS = "verified_with_limitations"
    CONTESTED = "contested"
    REJECTED = "rejected"
    DEPRECATED = "deprecated"


class EvidenceStrength(StringEnum):
    UNKNOWN = "unknown"
    WEAK = "weak"
    MODERATE = "moderate"
    STRONG = "strong"


class RecordType(StringEnum):
    EQUATION = "equation"
    MODEL = "model"
    CONSTITUTIVE_LAW = "constitutive_law"
    GOVERNING_EQUATION = "governing_equation"
    EMPIRICAL_CORRELATION = "empirical_correlation"
    ALGORITHM = "algorithm"
    IMPLEMENTATION_PROCEDURE = "implementation_procedure"
    OTHER = "other"


class ConditionType(StringEnum):
    ASSUMPTION = "assumption"
    INITIAL_CONDITION = "initial_condition"
    BOUNDARY_CONDITION = "boundary_condition"
    VALIDITY_CONDITION = "validity_condition"
    INVALIDITY_CONDITION = "invalidity_condition"
    FAILURE_CONDITION = "failure_condition"
    OPERATING_CONDITION = "operating_condition"


class EvidenceType(StringEnum):
    TEXT = "text"
    EQUATION = "equation"
    PARAPHRASE = "paraphrase"
    IMAGE = "image"
    TABLE = "table"
    OTHER = "other"


class ProposalOperation(StringEnum):
    ADD_RECORD = "ADD_RECORD"
    UPDATE_RECORD = "UPDATE_RECORD"
    ADD_RELATION = "ADD_RELATION"
    CONTEST_RECORD = "CONTEST_RECORD"
    DEPRECATE_RECORD = "DEPRECATE_RECORD"


class ProposalStatus(StringEnum):
    DRAFT = "draft"
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    CONTESTED = "contested"
    DEFERRED = "deferred"


class LifecycleStatus(StringEnum):
    EXTRACTED = "extracted"
    PROPOSED = "proposed"
    UNDER_REVIEW = "under_review"
    VERIFIED = "verified"
    VERIFIED_WITH_LIMITATIONS = "verified_with_limitations"
    CONTESTED = "contested"
    REJECTED = "rejected"
    DEPRECATED = "deprecated"


@dataclass(slots=True)
class SourceScope:
    paper_id: str
    source_file: str | None = None
    page: int | None = None
    section_id: str | None = None
    section_name: str | None = None
    chunk_id: str | None = None


@dataclass(slots=True)
class UnitDefinition:
    unit_text: str
    normalized_unit: str | None = None
    unit_system: str | None = None
    dimensional_category: str | None = None


@dataclass(slots=True)
class ValidityRange:
    quantity: str
    lower_bound: float | int | None = None
    upper_bound: float | int | None = None
    lower_inclusive: bool = True
    upper_inclusive: bool = True
    unit: UnitDefinition | None = None
    source_evidence: list[str] = field(default_factory=list)


@dataclass(slots=True)
class Quantity:
    name: str
    symbol: str | None = None
    role: str | None = None
    description: str | None = None
    unit: UnitDefinition | None = None
    value: Any | None = None
    source_evidence: list[str] = field(default_factory=list)


@dataclass(slots=True)
class Parameter:
    name: str
    symbol: str | None = None
    description: str | None = None
    unit: UnitDefinition | None = None
    calibration_requirement: str | None = None
    known_range: ValidityRange | None = None
    source_evidence: list[str] = field(default_factory=list)


@dataclass(slots=True)
class Condition:
    condition_type: ConditionType
    description: str
    structured_range: ValidityRange | None = None
    directly_extracted: bool | None = None
    evidence: list[str] = field(default_factory=list)


@dataclass(slots=True)
class Evidence:
    evidence_id: str
    paper_id: str
    source_file: str
    page: int | None = None
    section_id: str | None = None
    section_name: str | None = None
    chunk_id: str | None = None
    evidence_text: str = ""
    evidence_type: EvidenceType = EvidenceType.TEXT
    direct_quotation: bool = False
    extraction_agent: str | None = None
    verification_agent: str | None = None
    evidence_strength: EvidenceStrength = EvidenceStrength.UNKNOWN


@dataclass(slots=True)
class Provenance:
    paper_id: str
    source_file: str
    page: int | None = None
    section_id: str | None = None
    section_name: str | None = None
    chunk_id: str | None = None
    source_artifact: str | None = None
    extracting_actor: str | None = None
    created_at: str | None = None
    schema_version: str = SCHEMA_VERSION


@dataclass(slots=True)
class ImplementationStep:
    order: int
    instruction: str
    required_inputs: list[str] = field(default_factory=list)
    produced_outputs: list[str] = field(default_factory=list)
    unit_notes: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    supporting_evidence: list[str] = field(default_factory=list)


@dataclass(slots=True)
class AlternativeModelReference:
    referenced_record_id: str
    relationship_type: str
    comparison_note: str | None = None
    evidence: list[str] = field(default_factory=list)


@dataclass(slots=True)
class VerificationResult:
    verification_id: str
    subject_record_id: str
    verifier: str
    verification_categories: list[str]
    overall_status: VerificationStatus
    findings: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    evidence: list[str] = field(default_factory=list)
    timestamp: str = ""
    rationale: str | None = None


@dataclass(slots=True)
class LifecycleTransition:
    prior_status: LifecycleStatus
    new_status: LifecycleStatus
    actor: str
    timestamp: str
    reason: str
    supporting_evidence_ids: list[str] = field(default_factory=list)


@dataclass(slots=True)
class EngineeringKnowledgeRecord:
    record_id: str
    record_type: RecordType
    name: str
    source_scope: SourceScope
    provenance: Provenance
    extraction_status: ExtractionStatus
    verification_status: VerificationStatus
    created_by: str
    created_at: str
    schema_version: str = SCHEMA_VERSION
    status_rationale: str | None = None
    transition_history: list[LifecycleTransition] = field(default_factory=list)
    original_equation: str | None = None
    normalized_equation: str | None = None
    canonical_equation_key: str | None = None
    model_family: str | None = None
    purpose: str | None = None
    physical_meaning: str | None = None
    target_quantities: list[str] = field(default_factory=list)
    inputs: list[Quantity] = field(default_factory=list)
    outputs: list[Quantity] = field(default_factory=list)
    variables: list[Quantity] = field(default_factory=list)
    parameters: list[Parameter] = field(default_factory=list)
    assumptions: list[Condition] = field(default_factory=list)
    initial_conditions: list[Condition] = field(default_factory=list)
    boundary_conditions: list[Condition] = field(default_factory=list)
    applicable_materials: list[str] = field(default_factory=list)
    applicable_regimes: list[str] = field(default_factory=list)
    validity_conditions: list[Condition] = field(default_factory=list)
    validity_ranges: list[ValidityRange] = field(default_factory=list)
    invalidity_conditions: list[Condition] = field(default_factory=list)
    calibration_requirements: list[str] = field(default_factory=list)
    implementation_procedure: list[ImplementationStep] = field(default_factory=list)
    numerical_considerations: list[str] = field(default_factory=list)
    alternatives: list[AlternativeModelReference] = field(default_factory=list)
    evidence: list[Evidence] = field(default_factory=list)
    evidence_strength: EvidenceStrength = EvidenceStrength.UNKNOWN
    limitations: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)


@dataclass(slots=True)
class UpdateProposal:
    proposal_id: str
    operation: ProposalOperation
    proposer: str
    rationale: str
    evidence: list[str]
    status: ProposalStatus
    created_at: str
    schema_version: str = SCHEMA_VERSION
    target_record_id: str | None = None
    target_relation: dict[str, Any] | None = None
    proposed_payload: dict[str, Any] | None = None
