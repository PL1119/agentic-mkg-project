"""Mode selection helpers for the dual Streamlit experience."""

from __future__ import annotations


LEGACY_MKG_MODE = "LEGACY_MKG"
GOVERNED_ENGINEERING_MODE = "GOVERNED_ENGINEERING"
DEFAULT_MODE = LEGACY_MKG_MODE

MODE_LABELS = {
    LEGACY_MKG_MODE: "Legacy MKG Search",
    GOVERNED_ENGINEERING_MODE: "Governed Engineering Assistant",
}

MODE_DESCRIPTIONS = {
    LEGACY_MKG_MODE: "Searches the synthesized flat MKG using the existing TF-IDF retrieval path.",
    GOVERNED_ENGINEERING_MODE: "Uses Controller-approved engineering knowledge, applicability-aware graph retrieval, and grounded engineering answers.",
}


def mode_options() -> list[str]:
    return [LEGACY_MKG_MODE, GOVERNED_ENGINEERING_MODE]


def mode_label(mode: str) -> str:
    return MODE_LABELS.get(mode, mode)


def mode_description(mode: str) -> str:
    return MODE_DESCRIPTIONS.get(mode, "")
