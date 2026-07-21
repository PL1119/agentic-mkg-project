"""Dataclasses for Builder outputs and parsing results."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from src.engineering_knowledge import EngineeringKnowledgeRecord

from .constants import BUILDER_OUTPUT_SCHEMA_VERSION, BUILDER_VERSION


@dataclass(slots=True)
class FieldSupportAnnotation:
    field_path: str
    label: str
    supporting_evidence_ids: list[str] = field(default_factory=list)
    rationale: str | None = None
    confidence: str | None = None
    warning: str | None = None


@dataclass(slots=True)
class BuilderRejectedCandidate:
    candidate_name: str
    reason: str
    details: list[str] = field(default_factory=list)


@dataclass(slots=True)
class BuilderOutput:
    source_packet_id: str
    builder_version: str = BUILDER_VERSION
    timestamp: str = ""
    candidate_records: list[dict[str, Any]] = field(default_factory=list)
    field_support_annotations: list[FieldSupportAnnotation] = field(default_factory=list)
    confidence_notes: list[str] = field(default_factory=list)
    unsupported_notes: list[str] = field(default_factory=list)
    inferred_field_annotations: list[FieldSupportAnnotation] = field(default_factory=list)
    rejected_candidates: list[BuilderRejectedCandidate] = field(default_factory=list)
    authoritative: bool = False
    schema_version: str = BUILDER_OUTPUT_SCHEMA_VERSION


@dataclass(slots=True)
class ParsedCandidate:
    record: EngineeringKnowledgeRecord
    field_support_annotations: list[FieldSupportAnnotation] = field(default_factory=list)
    validation_errors: list[str] = field(default_factory=list)
    audit_notes: list[str] = field(default_factory=list)


@dataclass(slots=True)
class ParsedBuilderOutput:
    source_packet_id: str
    raw_output_path: str | None = None
    parser_errors: list[str] = field(default_factory=list)
    valid_records: list[ParsedCandidate] = field(default_factory=list)
    rejected_candidates: list[BuilderRejectedCandidate] = field(default_factory=list)
