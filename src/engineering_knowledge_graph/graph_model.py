"""Graph snapshot models and read-only accessors for engineering knowledge."""

from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Any

import networkx as nx
from src.engineering_knowledge import model_to_dict

from .constants import SNAPSHOT_SCHEMA_VERSION, VERSION_MANIFEST_SCHEMA_VERSION
from .edge_models import GraphEdge
from .node_models import GraphNode


@dataclass(slots=True)
class GraphSnapshot:
    graph_version: str | None
    parent_version: str | None
    snapshot_id: str
    nodes: list[GraphNode] = field(default_factory=list)
    edges: list[GraphEdge] = field(default_factory=list)
    traceability_index: dict[str, Any] = field(default_factory=dict)
    applied_change_plan_ids: list[str] = field(default_factory=list)
    created_at: str = ""
    created_by: str = ""
    schema_version: str = SNAPSHOT_SCHEMA_VERSION


@dataclass(slots=True)
class GraphVersionManifest:
    graph_version: str
    parent_version: str | None
    snapshot_id: str
    applied_change_plan_ids: list[str] = field(default_factory=list)
    node_count: int = 0
    edge_count: int = 0
    active_node_count: int = 0
    active_edge_count: int = 0
    pending_count: int = 0
    rejected_count: int = 0
    created_at: str = ""
    created_by: str = ""
    schema_version: str = VERSION_MANIFEST_SCHEMA_VERSION
    content_checksum: str = ""


class EngineeringGraphView:
    """Read-only view over a graph snapshot for future Graph-RAG consumers."""

    def __init__(self, snapshot: GraphSnapshot, pending_items: list[dict[str, Any]] | None = None, rejected_items: list[dict[str, Any]] | None = None):
        self._snapshot = snapshot
        self._pending_items = pending_items or []
        self._rejected_items = rejected_items or []
        self._graph = nx.MultiDiGraph()
        for node in snapshot.nodes:
            self._graph.add_node(node.node_id, data=copy.deepcopy(node))
        for edge in snapshot.edges:
            self._graph.add_edge(edge.source_node_id, edge.target_node_id, key=edge.edge_id, data=copy.deepcopy(edge))

    @property
    def graph_version(self) -> str | None:
        return self._snapshot.graph_version

    def get_node(self, node_id: str) -> dict[str, Any] | None:
        if node_id not in self._graph:
            return None
        return copy.deepcopy(model_to_dict(self._graph.nodes[node_id]["data"]))

    def get_neighbors(self, node_id: str, relation: str | None = None) -> list[dict[str, Any]]:
        if node_id not in self._graph:
            return []
        neighbors: list[dict[str, Any]] = []
        for _, target, _, payload in self._graph.out_edges(node_id, keys=True, data=True):
            edge = payload["data"]
            if relation and edge.relation.value != relation:
                continue
            neighbors.append(
                {
                    "node": self.get_node(target),
                    "edge": copy.deepcopy(model_to_dict(edge)),
                }
            )
        return neighbors

    def get_equation_record(self, node_id: str) -> dict[str, Any] | None:
        node = self.get_node(node_id)
        if not node or node["node_type"] != "EquationModel":
            return None
        return node

    def get_evidence_for_node(self, node_id: str) -> list[dict[str, Any]]:
        evidence = []
        for item in self.get_neighbors(node_id, relation="DERIVED_FROM"):
            node = item["node"]
            if node and node["node_type"] == "Evidence":
                evidence.append(node)
        return evidence

    def get_applicability_for_equation(self, node_id: str) -> dict[str, Any]:
        node = self.get_node(node_id)
        if not node:
            return {"materials": [], "regimes": []}
        materials = []
        for item in self.get_neighbors(node_id, relation="APPLIES_TO_MATERIAL"):
            if item["node"]:
                materials.append(item["node"])
        regimes = copy.deepcopy(node["attributes"].get("applicable_regimes", []))
        return {"materials": materials, "regimes": regimes}

    def get_implementation_procedure(self, node_id: str) -> list[dict[str, Any]]:
        procedures = []
        for item in self.get_neighbors(node_id, relation="HAS_PROCEDURE"):
            if item["node"]:
                procedures.append(item["node"])
        return procedures

    def get_verification_summary(self, node_id: str) -> list[dict[str, Any]]:
        summaries = []
        for item in self.get_neighbors(node_id, relation="VERIFIED_BY"):
            if item["node"]:
                summaries.append(item["node"])
        return summaries

    def get_traceability(self, node_or_edge_id: str) -> dict[str, Any] | None:
        return copy.deepcopy(self._snapshot.traceability_index.get(node_or_edge_id))

    def list_pending_items(self) -> list[dict[str, Any]]:
        return copy.deepcopy(self._pending_items)

    def list_rejected_items(self) -> list[dict[str, Any]]:
        return copy.deepcopy(self._rejected_items)
