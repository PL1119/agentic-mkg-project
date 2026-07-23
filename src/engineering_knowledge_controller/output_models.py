"""Typed models for Phase 3A4 controller packets and decisions."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any

from .constants import CONTROLLER_IDENTITY, CONTROLLER_INPUT_SCHEMA_VERSION, CONTROLLER_OUTPUT_SCHEMA_VERSION, CONTROLLER_VERSION


class StringEnum(str, Enum):
    def __str__(self) -> str:
        return self.value


class GraphAction(StringEnum):
    ACCEPT = "ACCEPT"
    REQUEST_REVISION = "REQUEST_REVISION"
    HOLD_FOR_MORE_EVIDENCE = "HOLD_FOR_MORE_EVIDENCE"
    REJECT = "REJECT"


class DecisionSeverity(StringEnum):
    INFORMATIONAL = "informational"
    MINOR = "minor"
    MAJOR = "major"
    CRITICAL = "critical"


@dataclass(slots=True)
class ControllerTraceability:
    paper_id: str
    source_file: str | None = None
    page: int | None = None
    section_id: str | None = None
    section_name: str | None = None
    chunk_id: str | None = None
    source_builder_packet_id: str | None = None
    original_builder_proposal_id: str | None = None
    reviewed_proposal_id: str | None = None
    verification_result_id: str | None = None
    subject_record_id: str | None = None
    provenance: dict[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ControllerInputPacket:
    controller_packet_id: str
    reviewed_proposal_id: str
    original_builder_proposal_id: str
    source_builder_packet_id: str
    verification_result_id: str
    subject_record_id: str
    reviewed_proposal: dict[str, Any]
    verification_result: dict[str, Any]
    traceability: ControllerTraceability
    builder_limitations: list[str] = field(default_factory=list)
    verifier_limitations: list[str] = field(default_factory=list)
    requested_revisions: list[str] = field(default_factory=list)
    evidence_references: list[str] = field(default_factory=list)
    schema_version: str = CONTROLLER_INPUT_SCHEMA_VERSION


@dataclass(slots=True)
class ControllerDecision:
    decision_id: str
    controller_packet_id: str
    reviewed_proposal_id: str
    original_builder_proposal_id: str
    verification_result_id: str
    subject_record_id: str
    action: GraphAction
    reasoning_summary: str
    reasoning_details: list[str] = field(default_factory=list)
    blocking_issues: list[str] = field(default_factory=list)
    requested_revisions: list[str] = field(default_factory=list)
    supporting_evidence: list[str] = field(default_factory=list)
    controller_identity: str = CONTROLLER_IDENTITY
    controller_version: str = CONTROLLER_VERSION
    authoritative: bool = False
    schema_version: str = CONTROLLER_OUTPUT_SCHEMA_VERSION
    traceability: ControllerTraceability | None = None
    severity: DecisionSeverity = DecisionSeverity.INFORMATIONAL


@dataclass(slots=True)
class ProposalTraceabilityRecord:
    controller_packet_id: str
    decision_id: str
    reviewed_proposal_id: str
    original_builder_proposal_id: str
    verification_result_id: str
    subject_record_id: str
    paper_id: str
    source_file: str | None = None
    page: int | None = None
    section_id: str | None = None
    section_name: str | None = None
    chunk_id: str | None = None
    evidence_references: list[str] = field(default_factory=list)
    authoritative: bool = False

