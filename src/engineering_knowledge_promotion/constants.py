"""Constants for Phase 3B4 engineering knowledge promotion."""

from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_promotion"
SCHEMA_ROOT = PROJECT_ROOT / "schemas" / "engineering_knowledge_promotion"

BUILDER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_builder_prototype"
VERIFIER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_verifier_prototype"
CONTROLLER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_controller_prototype"
GRAPH_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_graph"
RETRIEVAL_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_graph_retrieval"
ANSWER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "grounded_engineering_answer"

REVIEW_ONLY_MODE = "REVIEW_ONLY"
EXPLICIT_APPROVAL_MODE = "EXPLICIT_APPROVAL"

AUDIT_SCHEMA_VERSION = "phase3b4.audit_record.v1"
READINESS_SCHEMA_VERSION = "phase3b4.readiness_assessment.v1"
REVIEW_PACKET_SCHEMA_VERSION = "phase3b4.review_packet.v1"
EVIDENCE_GAP_SCHEMA_VERSION = "phase3b4.evidence_gap.v1"
PROMOTION_DECISION_SCHEMA_VERSION = "phase3b4.promotion_decision.v1"
CORRECTION_SCHEMA_VERSION = "phase3b4.record_correction.v1"
PROMOTION_PLAN_SCHEMA_VERSION = "phase3b4.promotion_plan.v1"
PROMOTION_RESULT_SCHEMA_VERSION = "phase3b4.promotion_result.v1"

REAL_QUERY_SET = [
    "How is recoil pressure modeled?",
    "What equation predicts recoil pressure?",
    "What inputs are required for the recoil-pressure model?",
    "How is a moving heat source represented?",
    "What assumptions apply to the heat-source model?",
    "When should the selected equation not be used?",
    "Is the model applicable to titanium?",
    "Find a corrosion fatigue crack propagation model for titanium.",
]
