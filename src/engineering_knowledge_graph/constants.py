"""Constants for Phase 3A5 engineering-knowledge graph materialization."""

from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]

GRAPH_SCHEMA_VERSION = "phase3a5.engineering_graph.v1"
NODE_SCHEMA_VERSION = "phase3a5.graph_node.v1"
EDGE_SCHEMA_VERSION = "phase3a5.graph_edge.v1"
CHANGE_PLAN_SCHEMA_VERSION = "phase3a5.graph_change_plan.v1"
PENDING_ITEM_SCHEMA_VERSION = "phase3a5.pending_item.v1"
SNAPSHOT_SCHEMA_VERSION = "phase3a5.graph_snapshot.v1"
VERSION_MANIFEST_SCHEMA_VERSION = "phase3a5.version_manifest.v1"

GRAPH_ACTOR = "phase3a5_engineering_graph_materializer"
DEFAULT_MODE = "DRY_RUN"
APPLY_MODE = "APPLY_TO_ISOLATED_GRAPH"

GRAPH_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_graph"
CONTROLLER_OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_controller_prototype"

REAL_RUN_LABEL = "real_controller_run"
SYNTHETIC_RUN_LABEL = "synthetic_evaluation"
