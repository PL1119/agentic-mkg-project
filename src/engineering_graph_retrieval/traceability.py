"""Traceability helpers for engineering retrieval outputs."""

from __future__ import annotations

from copy import deepcopy

from src.engineering_knowledge_graph.graph_model import GraphSnapshot


def build_bundle_traceability(snapshot: GraphSnapshot, node_ids: list[str], edge_ids: list[str]) -> dict:
    index = snapshot.traceability_index
    return {
        "node_traceability": {node_id: deepcopy(index.get(node_id)) for node_id in node_ids if index.get(node_id)},
        "edge_traceability": {edge_id: deepcopy(index.get(edge_id)) for edge_id in edge_ids if index.get(edge_id)},
    }
