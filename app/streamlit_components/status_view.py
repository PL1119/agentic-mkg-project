"""Plain-language status metadata for governed answer outcomes."""

from __future__ import annotations

from src.grounded_engineering_answer.constants import (
    OUTCOME_ANSWER_AVAILABLE,
    OUTCOME_CONFLICTING_EVIDENCE,
    OUTCOME_MORE_INFORMATION_REQUIRED,
    OUTCOME_NO_APPLICABLE_MODEL,
    OUTCOME_NO_APPROVED_KNOWLEDGE,
    OUTCOME_PARTIAL_ANSWER,
    OUTCOME_SYNTHETIC_EVALUATION_ONLY,
    OUTCOME_UNSUPPORTED_REQUEST,
)


_STATUS_MAP = {
    OUTCOME_ANSWER_AVAILABLE: {
        "tone": "success",
        "title": "Grounded engineering answer available",
        "description": "A governed engineering model was selected with grounded supporting evidence.",
    },
    OUTCOME_PARTIAL_ANSWER: {
        "tone": "info",
        "title": "Partial governed answer",
        "description": "A relevant governed model was found, but important applicability details are still unresolved.",
    },
    OUTCOME_MORE_INFORMATION_REQUIRED: {
        "tone": "warning",
        "title": "More information is required",
        "description": "A potentially relevant governed model exists, but additional inputs are needed before safe use.",
    },
    OUTCOME_NO_APPROVED_KNOWLEDGE: {
        "tone": "info",
        "title": "No approved governed model is available",
        "description": "The governed graph currently has no Controller-approved engineering model that can answer this request.",
    },
    OUTCOME_NO_APPLICABLE_MODEL: {
        "tone": "info",
        "title": "No applicable governed model was selected",
        "description": "Retrieved governed candidates could not be recommended under the current applicability and evidence constraints.",
    },
    OUTCOME_CONFLICTING_EVIDENCE: {
        "tone": "warning",
        "title": "Conflicting evidence",
        "description": "The governed evidence is inconsistent enough that the system should abstain.",
    },
    OUTCOME_UNSUPPORTED_REQUEST: {
        "tone": "warning",
        "title": "Unsupported request",
        "description": "This request could not be answered safely from the governed engineering bundles alone.",
    },
    OUTCOME_SYNTHETIC_EVALUATION_ONLY: {
        "tone": "warning",
        "title": "Synthetic evaluation only",
        "description": "This answer uses synthetic evaluation knowledge and must not be treated as approved scientific guidance.",
    },
}


def answer_status_metadata(outcome: str) -> dict[str, str]:
    return _STATUS_MAP.get(
        outcome,
        {
            "tone": "info",
            "title": outcome or "Unknown answer status",
            "description": "No plain-language status description is available.",
        },
    )
