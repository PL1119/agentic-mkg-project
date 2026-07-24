"""Data models for Phase 3C4 governed pending-candidate transparency."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class WorkflowStageStatus:
    stage: str
    status: str
    detail: str
    completed: bool
    source_artifact: str | None = None


@dataclass(slots=True)
class PendingCandidate:
    candidate_id: str
    candidate_name: str
    source_hierarchy_level: str
    source_artifacts: list[str] = field(default_factory=list)
    authoritative: bool = False
    labels: list[str] = field(default_factory=list)
    equation_or_model_text: str | None = None
    paper_id: str | None = None
    page: int | None = None
    section_id: str | None = None
    section_name: str | None = None
    chunk_id: str | None = None
    lifecycle_status: str | None = None
    controller_decision: str | None = None
    controller_reasoning: str | None = None
    verification_status: str | None = None
    repair_status: str | None = None
    approval_status: str | None = None
    implementation_verifier_status: str | None = None
    suitability_assessment: str | None = None
    readiness_assessment: str | None = None
    applicability_summary: str | None = None
    purpose: str | None = None
    physical_meaning: str | None = None
    inputs: list[Any] = field(default_factory=list)
    outputs: list[Any] = field(default_factory=list)
    variables: list[Any] = field(default_factory=list)
    parameters: list[Any] = field(default_factory=list)
    assumptions: list[Any] = field(default_factory=list)
    material_applicability: list[Any] = field(default_factory=list)
    operating_regimes: list[str] = field(default_factory=list)
    evidence_excerpts: list[dict[str, Any]] = field(default_factory=list)
    evidence_ids: list[str] = field(default_factory=list)
    missing_information: list[str] = field(default_factory=list)
    blocking_issues: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    requested_revisions: list[str] = field(default_factory=list)
    recommended_next_steps: list[str] = field(default_factory=list)
    workflow_trace: list[WorkflowStageStatus] = field(default_factory=list)
    ranking_score: float = 0.0
    ranking_explanation: list[str] = field(default_factory=list)
    query_relevance_signals: list[str] = field(default_factory=list)
    human_review_required: bool = True


@dataclass(slots=True)
class PendingCandidateSelection:
    query_text: str
    selected_candidate_ids: list[str] = field(default_factory=list)
    selected_candidates: list[PendingCandidate] = field(default_factory=list)
    ranking_explanations: dict[str, list[str]] = field(default_factory=dict)
    source_hierarchy: list[str] = field(default_factory=list)
    authoritative_answer_available: bool = False
    schema_version: str = "phase3c4.pending_candidate_selection.v1"
