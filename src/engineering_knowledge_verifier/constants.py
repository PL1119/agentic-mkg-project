"""Shared constants for the Phase 3A3 Verifier prototype."""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
VERIFIER_VERSION = "phase3a3.verifier_prototype.v1"
VERIFIER_INPUT_SCHEMA_VERSION = "phase3a3.verifier_input.v1"
VERIFIER_OUTPUT_SCHEMA_VERSION = "phase3a3.verifier_output.v1"
VERIFIER_IDENTITY = "phase3a3_offline_verifier"
ASSESSMENT_MODE = "deterministic_offline_prototype"
BUILDER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_builder_prototype"
VERIFIER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_verifier_prototype"
