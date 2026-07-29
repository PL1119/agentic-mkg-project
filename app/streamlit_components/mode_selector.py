"""Mode selection helpers for the Streamlit experience."""

from __future__ import annotations


LEGACY_MKG_MODE = "LEGACY_MKG"
GOVERNED_ENGINEERING_MODE = "GOVERNED_ENGINEERING"
HUMAN_REVIEW_WORKBENCH_MODE = "HUMAN_REVIEW_WORKBENCH"
DEFAULT_MODE = LEGACY_MKG_MODE

MODE_LABELS = {
    LEGACY_MKG_MODE: "Legacy MKG Search",
    GOVERNED_ENGINEERING_MODE: "Governed Engineering Assistant",
    HUMAN_REVIEW_WORKBENCH_MODE: "Human Review Workbench",
}

MODE_DESCRIPTIONS = {
    LEGACY_MKG_MODE: "Searches the synthesized flat MKG using the existing TF-IDF retrieval path.",
    GOVERNED_ENGINEERING_MODE: "Uses Controller-approved engineering knowledge, applicability-aware graph retrieval, and grounded engineering answers.",
    HUMAN_REVIEW_WORKBENCH_MODE: (
        "Reviews governed engineering candidates from repository approval artifacts. "
        "AI and controller outputs are recommendations only; a human reviewer makes the final "
        "decision, and no record enters the approved graph until a valid human decision is submitted and validated."
    ),
}


def mode_options() -> list[str]:
    return [LEGACY_MKG_MODE, GOVERNED_ENGINEERING_MODE, HUMAN_REVIEW_WORKBENCH_MODE]


def mode_label(mode: str) -> str:
    return MODE_LABELS.get(mode, mode)


def mode_description(mode: str) -> str:
    return MODE_DESCRIPTIONS.get(mode, "")
