"""Constants for the Phase 3A4 Engineering Knowledge Graph Update Controller."""

from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

CONTROLLER_VERSION = "phase3a4.controller_prototype.v1"
CONTROLLER_IDENTITY = "phase3a4_graph_update_controller"
CONTROLLER_INPUT_SCHEMA_VERSION = "phase3a4.controller_input.v1"
CONTROLLER_OUTPUT_SCHEMA_VERSION = "phase3a4.controller_output.v1"

VERIFIER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_verifier_prototype"
CONTROLLER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_controller_prototype"
