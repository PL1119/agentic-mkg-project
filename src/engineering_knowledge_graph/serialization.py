"""Serialization and read-only loading for the engineering-knowledge graph."""

from __future__ import annotations

import csv
import json
from copy import deepcopy
from pathlib import Path
from typing import Any

import networkx as nx

from src.engineering_knowledge import model_to_dict, write_json_file

from .constants import GRAPH_OUTPUT_ROOT
from .edge_models import GraphEdge, RelationType
from .graph_model import EngineeringGraphView, GraphSnapshot
from .node_models import GraphNode, NodeType


def load_graph_snapshot(path: str | Path) -> GraphSnapshot:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    nodes = [
        GraphNode(
            node_id=item["node_id"],
            node_type=NodeType(item["node_type"]),
            label=item["label"],
            attributes=item.get("attributes", {}),
            source_record_ids=item.get("source_record_ids", []),
            evidence_ids=item.get("evidence_ids", []),
            provenance=item.get("provenance", {}),
            verification_status=item.get("verification_status", "unverified"),
            lifecycle_status=item.get("lifecycle_status", "proposed"),
            active=item.get("active", True),
            schema_version=item.get("schema_version", ""),
            introduced_in_version=item.get("introduced_in_version"),
            deprecated_in_version=item.get("deprecated_in_version"),
            created_at=item.get("created_at", ""),
            created_by=item.get("created_by", ""),
        )
        for item in payload.get("nodes", [])
    ]
    edges = [
        GraphEdge(
            edge_id=item["edge_id"],
            source_node_id=item["source_node_id"],
            target_node_id=item["target_node_id"],
            relation=RelationType(item["relation"]),
            attributes=item.get("attributes", {}),
            source_record_ids=item.get("source_record_ids", []),
            evidence_ids=item.get("evidence_ids", []),
            provenance=item.get("provenance", {}),
            verification_status=item.get("verification_status", "unverified"),
            active=item.get("active", True),
            schema_version=item.get("schema_version", ""),
            introduced_in_version=item.get("introduced_in_version"),
            deprecated_in_version=item.get("deprecated_in_version"),
            created_at=item.get("created_at", ""),
            created_by=item.get("created_by", ""),
        )
        for item in payload.get("edges", [])
    ]
    return GraphSnapshot(
        graph_version=payload.get("graph_version"),
        parent_version=payload.get("parent_version"),
        snapshot_id=payload.get("snapshot_id"),
        nodes=nodes,
        edges=edges,
        traceability_index=payload.get("traceability_index", {}),
        applied_change_plan_ids=payload.get("applied_change_plan_ids", []),
        created_at=payload.get("created_at", ""),
        created_by=payload.get("created_by", ""),
        schema_version=payload.get("schema_version", ""),
    )


def write_graph_snapshot(snapshot: GraphSnapshot, path: str | Path) -> Path:
    return write_json_file(snapshot, path)


def export_graph_csv(snapshot: GraphSnapshot, output_dir: Path) -> tuple[Path, Path]:
    nodes_path = output_dir / "graph_nodes.csv"
    edges_path = output_dir / "graph_edges.csv"
    node_rows = []
    for node in snapshot.nodes:
        node_rows.append(
            {
                "node_id": node.node_id,
                "node_type": node.node_type.value,
                "label": node.label,
                "active": node.active,
                "verification_status": node.verification_status,
                "lifecycle_status": node.lifecycle_status,
                "source_record_ids": json.dumps(node.source_record_ids, ensure_ascii=False),
                "evidence_ids": json.dumps(node.evidence_ids, ensure_ascii=False),
                "attributes": json.dumps(node.attributes, ensure_ascii=False, sort_keys=True),
                "provenance": json.dumps(node.provenance, ensure_ascii=False, sort_keys=True),
                "introduced_in_version": node.introduced_in_version,
                "deprecated_in_version": node.deprecated_in_version,
            }
        )
    edge_rows = []
    for edge in snapshot.edges:
        edge_rows.append(
            {
                "edge_id": edge.edge_id,
                "source_node_id": edge.source_node_id,
                "target_node_id": edge.target_node_id,
                "relation": edge.relation.value,
                "active": edge.active,
                "verification_status": edge.verification_status,
                "source_record_ids": json.dumps(edge.source_record_ids, ensure_ascii=False),
                "evidence_ids": json.dumps(edge.evidence_ids, ensure_ascii=False),
                "attributes": json.dumps(edge.attributes, ensure_ascii=False, sort_keys=True),
                "provenance": json.dumps(edge.provenance, ensure_ascii=False, sort_keys=True),
                "introduced_in_version": edge.introduced_in_version,
                "deprecated_in_version": edge.deprecated_in_version,
            }
        )
    with nodes_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(node_rows[0].keys()) if node_rows else ["node_id"])
        writer.writeheader()
        if node_rows:
            writer.writerows(node_rows)
    with edges_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(edge_rows[0].keys()) if edge_rows else ["edge_id"])
        writer.writeheader()
        if edge_rows:
            writer.writerows(edge_rows)
    return nodes_path, edges_path


def export_graph_graphml(snapshot: GraphSnapshot, output_dir: Path) -> Path:
    graph = nx.MultiDiGraph()
    for node in snapshot.nodes:
        graph.add_node(
            node.node_id,
            node_type=node.node_type.value,
            label=node.label,
            active=str(node.active).lower(),
            verification_status=node.verification_status,
            lifecycle_status=node.lifecycle_status,
            attributes_json=json.dumps(node.attributes, ensure_ascii=False, sort_keys=True),
            provenance_json=json.dumps(node.provenance, ensure_ascii=False, sort_keys=True),
            source_record_ids_json=json.dumps(node.source_record_ids, ensure_ascii=False),
            evidence_ids_json=json.dumps(node.evidence_ids, ensure_ascii=False),
        )
    for edge in snapshot.edges:
        graph.add_edge(
            edge.source_node_id,
            edge.target_node_id,
            key=edge.edge_id,
            edge_id=edge.edge_id,
            relation=edge.relation.value,
            active=str(edge.active).lower(),
            verification_status=edge.verification_status,
            attributes_json=json.dumps(edge.attributes, ensure_ascii=False, sort_keys=True),
            provenance_json=json.dumps(edge.provenance, ensure_ascii=False, sort_keys=True),
            source_record_ids_json=json.dumps(edge.source_record_ids, ensure_ascii=False),
            evidence_ids_json=json.dumps(edge.evidence_ids, ensure_ascii=False),
        )
    graphml_path = output_dir / "graph.graphml"
    nx.write_graphml(graph, graphml_path)
    return graphml_path


def load_current_engineering_graph(output_root: Path | None = None) -> EngineeringGraphView:
    root = output_root or GRAPH_OUTPUT_ROOT
    snapshot_path = root / "current" / "snapshot.json"
    pending_path = root / "pending" / "pending_items.json"
    rejected_path = root / "rejected" / "rejected_items.json"
    if not snapshot_path.exists():
        empty_snapshot = GraphSnapshot(graph_version=None, parent_version=None, snapshot_id="empty_snapshot")
        pending = json.loads(pending_path.read_text(encoding="utf-8")) if pending_path.exists() else []
        rejected = json.loads(rejected_path.read_text(encoding="utf-8")) if rejected_path.exists() else []
        return EngineeringGraphView(empty_snapshot, pending_items=pending, rejected_items=rejected)
    snapshot = load_graph_snapshot(snapshot_path)
    pending = json.loads(pending_path.read_text(encoding="utf-8")) if pending_path.exists() else []
    rejected = json.loads(rejected_path.read_text(encoding="utf-8")) if rejected_path.exists() else []
    return EngineeringGraphView(snapshot, pending_items=pending, rejected_items=rejected)


def get_graph_version(output_root: Path | None = None) -> str | None:
    return load_current_engineering_graph(output_root).graph_version


def get_node(node_id: str, output_root: Path | None = None) -> dict[str, Any] | None:
    return load_current_engineering_graph(output_root).get_node(node_id)


def get_neighbors(node_id: str, relation: str | None = None, output_root: Path | None = None) -> list[dict[str, Any]]:
    return load_current_engineering_graph(output_root).get_neighbors(node_id, relation=relation)


def get_equation_record(node_id: str, output_root: Path | None = None) -> dict[str, Any] | None:
    return load_current_engineering_graph(output_root).get_equation_record(node_id)


def get_evidence_for_node(node_id: str, output_root: Path | None = None) -> list[dict[str, Any]]:
    return load_current_engineering_graph(output_root).get_evidence_for_node(node_id)


def get_applicability_for_equation(node_id: str, output_root: Path | None = None) -> dict[str, Any]:
    return load_current_engineering_graph(output_root).get_applicability_for_equation(node_id)


def get_implementation_procedure(node_id: str, output_root: Path | None = None) -> list[dict[str, Any]]:
    return load_current_engineering_graph(output_root).get_implementation_procedure(node_id)


def get_verification_summary(node_id: str, output_root: Path | None = None) -> list[dict[str, Any]]:
    return load_current_engineering_graph(output_root).get_verification_summary(node_id)


def get_traceability(node_or_edge_id: str, output_root: Path | None = None) -> dict[str, Any] | None:
    return load_current_engineering_graph(output_root).get_traceability(node_or_edge_id)


def list_pending_items(output_root: Path | None = None) -> list[dict[str, Any]]:
    return load_current_engineering_graph(output_root).list_pending_items()


def list_rejected_items(output_root: Path | None = None) -> list[dict[str, Any]]:
    return load_current_engineering_graph(output_root).list_rejected_items()
