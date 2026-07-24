"""Validation helpers for Phase 3B5 templates."""

from __future__ import annotations

from typing import Any


REQUIRED_HUMAN_APPROVAL_FIELDS = {
    "reviewer_identity",
    "candidate_record_id",
    "decision",
    "rationale",
    "reviewed_evidence_ids",
    "approved_fields",
    "rejected_fields",
    "required_limitations",
    "required_warnings",
    "unresolved_gaps",
    "timestamp",
    "schema_version",
    "human_confirmation",
}


def validate_human_approval_template(document: dict[str, Any]) -> None:
    missing = REQUIRED_HUMAN_APPROVAL_FIELDS - set(document)
    if missing:
        raise ValueError(f"Missing required approval fields: {sorted(missing)}")
    if document["human_confirmation"] is not True:
        raise ValueError("Human approval template must preserve human_confirmation=true.")
