"""Constants for Phase 3C2 engineering implementation verification."""

from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_implementation_verifier"
SCHEMA_ROOT = PROJECT_ROOT / "schemas" / "engineering_implementation_verifier"
PROMPT_ROOT = PROJECT_ROOT / "prompts" / "engineering_implementation_verifier"

PACKET_SCHEMA_VERSION = "phase3c2.implementation_verification_packet.v1"
RESULT_SCHEMA_VERSION = "phase3c2.implementation_verification_result.v1"
REVISION_REQUEST_SCHEMA_VERSION = "phase3c2.implementation_revision_request.v1"

VERIFIER_IDENTITY = "phase3c2_engineering_implementation_verifier"
VERIFIER_VERSION = "v1"

REAL_EXECUTION_MODE = "REAL_GOVERNED"
SYNTHETIC_EXECUTION_MODE = "SYNTHETIC_EVALUATION"

OVERALL_VERIFIED_FOR_PROPOSAL_REVIEW = "VERIFIED_FOR_PROPOSAL_REVIEW"
OVERALL_VERIFIED_WITH_LIMITATIONS = "VERIFIED_WITH_LIMITATIONS"
OVERALL_REVISION_REQUIRED = "REVISION_REQUIRED"
OVERALL_MORE_INFORMATION_REQUIRED = "MORE_INFORMATION_REQUIRED"
OVERALL_NOT_SUITABLE = "NOT_SUITABLE"
OVERALL_CONTRADICTED = "CONTRADICTED"
OVERALL_INSUFFICIENT_EVIDENCE = "INSUFFICIENT_EVIDENCE"
OVERALL_INVALID_PROPOSAL = "INVALID_PROPOSAL"

SUITABILITY_SUITABLE = "SUITABLE"
SUITABILITY_POTENTIALLY_SUITABLE = "POTENTIALLY_SUITABLE"
SUITABILITY_NOT_SUITABLE = "NOT_SUITABLE"
SUITABILITY_INSUFFICIENT_INFORMATION = "INSUFFICIENT_INFORMATION"

READINESS_READY_FOR_HUMAN_REVIEW = "READY_FOR_HUMAN_REVIEW"
READINESS_PARTIALLY_SPECIFIED = "PARTIALLY_SPECIFIED"
READINESS_MISSING_REQUIRED_INPUTS = "MISSING_REQUIRED_INPUTS"
READINESS_MISSING_IMPLEMENTATION_DETAILS = "MISSING_IMPLEMENTATION_DETAILS"
READINESS_NOT_IMPLEMENTABLE = "NOT_IMPLEMENTABLE_FROM_AVAILABLE_EVIDENCE"
READINESS_UNSAFE_TO_RECOMMEND = "UNSAFE_TO_RECOMMEND"

STATUS_SUPPORTED = "SUPPORTED"
STATUS_SUPPORTED_WITH_LIMITATIONS = "SUPPORTED_WITH_LIMITATIONS"
STATUS_UNSUPPORTED = "UNSUPPORTED"
STATUS_CONTRADICTED = "CONTRADICTED"
STATUS_INSUFFICIENT_INFORMATION = "INSUFFICIENT_INFORMATION"
STATUS_NOT_APPLICABLE = "NOT_APPLICABLE"

REAL_RUN_LABEL = "real_mode"
SYNTHETIC_RUN_LABEL = "synthetic_mode"

PROTECTED_PATHS = [
    "src/graph_retrieval.py",
    "src/grounded_answer.py",
    "src/graph_builder.py",
    "src/tree_graph_builder.py",
    "src/prepare_codex_packets.py",
    "src/agents/extractor_agent.py",
    "src/agents/verifier_agent.py",
    "app/streamlit_app.py",
    "app/streamlit_engineering.py",
    "outputs/retrieval/how_is_recoil_pressure_modeled_top5.json",
    "outputs/answers/how_is_recoil_pressure_modeled_answer.json",
]

PROTECTED_GLOBS = [
    "prompts/*.md",
    "schemas/*.json",
    "schemas/engineering_graph_retrieval/*.json",
    "schemas/grounded_engineering_answer/*.json",
    "outputs/engineering_graph_retrieval/results/*.json",
    "outputs/grounded_engineering_answer/answers/*.json",
    "outputs/grounded_engineering_answer/synthetic_evaluation/answers/*.json",
    "outputs/engineering_knowledge_graph/**/*.json",
    "outputs/engineering_knowledge_promotion/**/*.json",
    "outputs/engineering_knowledge_repair/**/*.json",
    "outputs/engineering_implementer/**/*.json",
]
