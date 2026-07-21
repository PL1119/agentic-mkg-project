"""Lifecycle transition rules for engineering knowledge records."""

from __future__ import annotations

from dataclasses import replace

from .models import (
    EngineeringKnowledgeRecord,
    ExtractionStatus,
    LifecycleStatus,
    LifecycleTransition,
    VerificationStatus,
)


class LifecycleTransitionError(ValueError):
    """Raised when a lifecycle transition is not allowed."""


ALLOWED_TRANSITIONS: dict[LifecycleStatus, set[LifecycleStatus]] = {
    LifecycleStatus.EXTRACTED: {LifecycleStatus.PROPOSED},
    LifecycleStatus.PROPOSED: {LifecycleStatus.UNDER_REVIEW},
    LifecycleStatus.UNDER_REVIEW: {
        LifecycleStatus.VERIFIED,
        LifecycleStatus.VERIFIED_WITH_LIMITATIONS,
        LifecycleStatus.CONTESTED,
        LifecycleStatus.REJECTED,
    },
    LifecycleStatus.VERIFIED: {
        LifecycleStatus.CONTESTED,
        LifecycleStatus.DEPRECATED,
    },
    LifecycleStatus.VERIFIED_WITH_LIMITATIONS: {
        LifecycleStatus.CONTESTED,
        LifecycleStatus.DEPRECATED,
    },
    LifecycleStatus.CONTESTED: {
        LifecycleStatus.UNDER_REVIEW,
        LifecycleStatus.REJECTED,
        LifecycleStatus.VERIFIED_WITH_LIMITATIONS,
    },
    LifecycleStatus.REJECTED: set(),
    LifecycleStatus.DEPRECATED: set(),
}


def current_lifecycle_status(record: EngineeringKnowledgeRecord) -> LifecycleStatus:
    if record.verification_status == VerificationStatus.UNVERIFIED:
        return LifecycleStatus(record.extraction_status.value)
    return LifecycleStatus(record.verification_status.value)


def _apply_status(record: EngineeringKnowledgeRecord, new_status: LifecycleStatus) -> EngineeringKnowledgeRecord:
    updated = replace(record)
    if new_status in {
        LifecycleStatus.EXTRACTED,
        LifecycleStatus.PROPOSED,
        LifecycleStatus.UNDER_REVIEW,
    }:
        updated.extraction_status = ExtractionStatus(new_status.value)
        updated.verification_status = VerificationStatus.UNVERIFIED
    else:
        updated.extraction_status = ExtractionStatus.UNDER_REVIEW
        updated.verification_status = VerificationStatus(new_status.value)
    return updated


def apply_lifecycle_transition(
    record: EngineeringKnowledgeRecord,
    *,
    new_status: LifecycleStatus | str,
    actor: str,
    timestamp: str,
    reason: str,
    supporting_evidence_ids: list[str] | None = None,
) -> EngineeringKnowledgeRecord:
    target_status = LifecycleStatus(new_status)
    current_status = current_lifecycle_status(record)
    if target_status not in ALLOWED_TRANSITIONS[current_status]:
        raise LifecycleTransitionError(f"Illegal lifecycle transition: {current_status.value} -> {target_status.value}")
    if not str(reason).strip():
        raise LifecycleTransitionError("Lifecycle transition reason is required.")
    if not str(actor).strip():
        raise LifecycleTransitionError("Lifecycle transition actor is required.")
    if not str(timestamp).strip():
        raise LifecycleTransitionError("Lifecycle transition timestamp is required.")

    updated = _apply_status(record, target_status)
    transition = LifecycleTransition(
        prior_status=current_status,
        new_status=target_status,
        actor=str(actor).strip(),
        timestamp=str(timestamp).strip(),
        reason=str(reason).strip(),
        supporting_evidence_ids=list(supporting_evidence_ids or []),
    )
    updated.transition_history = [*record.transition_history, transition]
    if target_status in {
        LifecycleStatus.CONTESTED,
        LifecycleStatus.REJECTED,
        LifecycleStatus.DEPRECATED,
        LifecycleStatus.VERIFIED_WITH_LIMITATIONS,
    }:
        updated.status_rationale = str(reason).strip()
    return updated
