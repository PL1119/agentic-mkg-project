"""Typed change-plan and audit models for engineering-knowledge graph materialization."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .constants import CHANGE_PLAN_SCHEMA_VERSION, PENDING_ITEM_SCHEMA_VERSION


@dataclass(slots=True)
class GraphChangePlan:
    change_plan_id: str
    base_graph_version: str | None
    controller_decision_id: str
    proposal_id: str
    source_record_id: str
    operation: str
    nodes_to_add: list[dict[str, Any]] = field(default_factory=list)
    nodes_to_update: list[dict[str, Any]] = field(default_factory=list)
    nodes_to_deprecate: list[str] = field(default_factory=list)
    edges_to_add: list[dict[str, Any]] = field(default_factory=list)
    edges_to_update: list[dict[str, Any]] = field(default_factory=list)
    edges_to_deprecate: list[str] = field(default_factory=list)
    duplicate_candidates: list[dict[str, Any]] = field(default_factory=list)
    conflicts: list[str] = field(default_factory=list)
    validation_warnings: list[str] = field(default_factory=list)
    traceability: dict[str, Any] = field(default_factory=dict)
    eligible_for_apply: bool = False
    created_at: str = ""
    schema_version: str = CHANGE_PLAN_SCHEMA_VERSION


@dataclass(slots=True)
class PendingItem:
    item_id: str
    decision_action: str
    reason: str
    required_evidence: list[str] = field(default_factory=list)
    requested_revisions: list[str] = field(default_factory=list)
    builder_proposal_id: str | None = None
    verifier_result_id: str | None = None
    controller_decision_id: str | None = None
    source_record_id: str | None = None
    source_provenance: dict[str, Any] = field(default_factory=dict)
    last_reviewed_timestamp: str = ""
    schema_version: str = PENDING_ITEM_SCHEMA_VERSION


@dataclass(slots=True)
class RejectedItem:
    item_id: str
    decision_action: str
    reason: str
    builder_proposal_id: str | None = None
    verifier_result_id: str | None = None
    controller_decision_id: str | None = None
    source_record_id: str | None = None
    source_provenance: dict[str, Any] = field(default_factory=dict)
    evidence_references: list[str] = field(default_factory=list)
    last_reviewed_timestamp: str = ""
    schema_version: str = PENDING_ITEM_SCHEMA_VERSION
