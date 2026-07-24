"""Packet models for Phase 3C2 implementation verification."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any

from .constants import PACKET_SCHEMA_VERSION


def _stable_hash(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:12]


def generate_packet_id(implementation_proposal_id: str, retrieval_result_id: str, execution_mode: str) -> str:
    return f"engr_impl_verify_packet_{_stable_hash([implementation_proposal_id, retrieval_result_id, execution_mode])}"


@dataclass(slots=True)
class EngineeringImplementationVerificationPacket:
    packet_id: str
    implementation_proposal: dict[str, Any]
    engineering_request: dict[str, Any]
    retrieval_result: dict[str, Any]
    support_bundles: list[dict[str, Any]] = field(default_factory=list)
    selected_support_bundle: dict[str, Any] | None = None
    grounded_answer: dict[str, Any] | None = None
    governed_equation_record: dict[str, Any] | None = None
    related_graph_nodes: list[dict[str, Any]] = field(default_factory=list)
    related_graph_edges: list[dict[str, Any]] = field(default_factory=list)
    verification_metadata: dict[str, Any] = field(default_factory=dict)
    governance_metadata: dict[str, Any] = field(default_factory=dict)
    provenance_metadata: dict[str, Any] = field(default_factory=dict)
    traceability: dict[str, Any] = field(default_factory=dict)
    known_inputs_supplied: list[dict[str, Any]] = field(default_factory=list)
    missing_required_inputs: list[dict[str, Any]] = field(default_factory=list)
    approved_limitations: list[str] = field(default_factory=list)
    required_warnings: list[str] = field(default_factory=list)
    evidence_references: list[dict[str, Any]] = field(default_factory=list)
    graph_references: list[dict[str, Any]] = field(default_factory=list)
    synthetic_evaluation: bool = False
    execution_mode: str = ""
    source_artifacts: dict[str, str] = field(default_factory=dict)
    schema_version: str = PACKET_SCHEMA_VERSION
