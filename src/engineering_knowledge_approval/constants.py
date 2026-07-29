"""Constants for Phase 3C3 engineering knowledge approval."""

from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_approval"
SCHEMA_ROOT = PROJECT_ROOT / "schemas" / "engineering_knowledge_approval"

REPAIR_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_repair"
PROMOTION_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_promotion"
GRAPH_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_graph"
RETRIEVAL_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_graph_retrieval"
ANSWER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "grounded_engineering_answer"
IMPLEMENTER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_implementer"
IMPLEMENTATION_VERIFIER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_implementation_verifier"
STREAMLIT_APP_ROOT = PROJECT_ROOT / "app"

HUMAN_APPROVAL_PACKET_SCHEMA_VERSION = "phase3c3.human_approval_packet.v1"
HUMAN_APPROVAL_DECISION_SCHEMA_VERSION = "phase3c3.human_approval_decision.v1"
APPROVAL_RESULT_SCHEMA_VERSION = "phase3c3.approval_result.v1"

REAL_MODE = "REAL"
SYNTHETIC_MODE = "SYNTHETIC"

REAL_PILOT_RECORD_ID = "ekr_eq_d7bc51d39e69"
REAL_PILOT_QUERY_SLUG = "real_mode_pressure_equation"
REAL_PILOT_SLUG = "temperature_dependent_recoil_pressure"
SYNTHETIC_PILOT_SLUG = "synthetic_temperature_dependent_recoil_pressure"

REQUIRED_CONFIRMATION_TEXT = "I explicitly approve only the scoped engineering knowledge and limitations stated in this decision."
APPROVAL_STATUS_AWAITING_HUMAN_APPROVAL = "AWAITING_HUMAN_APPROVAL"

DISALLOWED_HUMAN_REVIEWER_TOKENS = {
    "ai",
    "automated",
    "automated reviewer",
    "automation",
    "codex",
    "llm",
    "model",
    "openai",
    "system",
}

PROTECTED_PATHS = [
    PROJECT_ROOT / "outputs" / "engineering_knowledge_builder_prototype",
    PROJECT_ROOT / "outputs" / "engineering_knowledge_verifier_prototype",
    PROJECT_ROOT / "outputs" / "engineering_knowledge_controller_prototype",
    PROJECT_ROOT / "outputs" / "engineering_knowledge_graph",
    PROJECT_ROOT / "outputs" / "engineering_graph_retrieval",
    PROJECT_ROOT / "outputs" / "grounded_engineering_answer",
    PROJECT_ROOT / "outputs" / "engineering_implementer",
    PROJECT_ROOT / "outputs" / "engineering_implementation_verifier",
    PROJECT_ROOT / "app" / "streamlit_app.py",
    PROJECT_ROOT / "app" / "streamlit_engineering.py",
    PROJECT_ROOT / "app" / "streamlit_components",
]
