"""Constants for Phase 3B5 evidence repair."""

from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_repair"
SCHEMA_ROOT = PROJECT_ROOT / "schemas" / "engineering_knowledge_repair"

BUILDER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_builder_prototype"
VERIFIER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_verifier_prototype"
CONTROLLER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_controller_prototype"
PROMOTION_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_promotion"
VERIFIED_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "codex_verified"
MATH_CHUNK_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "math_chunks"
PAGE_IMAGE_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "page_images"

REPAIR_PACKET_SCHEMA_VERSION = "phase3b5.evidence_repair_packet.v1"
REPAIRED_RECORD_SCHEMA_VERSION = "phase3b5.repaired_record.v1"
READINESS_SCHEMA_VERSION = "phase3b5.readiness.v1"
HUMAN_APPROVAL_SCHEMA_VERSION = "phase3b5.human_approval_decision.v1"
REVIEW_PACKET_SCHEMA_VERSION = "phase3b5.review_packet.v1"
REPAIR_RESULT_SCHEMA_VERSION = "phase3b5.repair_result.v1"

TARGET_CANDIDATES = (
    "temperature_dependent_recoil_pressure",
    "effective_absorptivity_model",
    "porosity_response_surface",
)
