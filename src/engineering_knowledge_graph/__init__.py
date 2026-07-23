"""Governed engineering-knowledge graph materialization package for Phase 3A5."""

from .constants import APPLY_MODE, DEFAULT_MODE, GRAPH_OUTPUT_ROOT, GRAPH_SCHEMA_VERSION
from .materializer import build_change_plan_for_input, inspect_phase3a4_outputs, run_engineering_graph_materialization
from .serialization import (
    get_applicability_for_equation,
    get_evidence_for_node,
    get_equation_record,
    get_graph_version,
    get_implementation_procedure,
    get_neighbors,
    get_node,
    get_traceability,
    get_verification_summary,
    list_pending_items,
    list_rejected_items,
    load_current_engineering_graph,
)

__all__ = [
    "APPLY_MODE",
    "DEFAULT_MODE",
    "GRAPH_OUTPUT_ROOT",
    "GRAPH_SCHEMA_VERSION",
    "build_change_plan_for_input",
    "get_applicability_for_equation",
    "get_evidence_for_node",
    "get_equation_record",
    "get_graph_version",
    "get_implementation_procedure",
    "get_neighbors",
    "get_node",
    "get_traceability",
    "get_verification_summary",
    "inspect_phase3a4_outputs",
    "list_pending_items",
    "list_rejected_items",
    "load_current_engineering_graph",
    "run_engineering_graph_materialization",
]
