"""Bounded connected support-subgraph retrieval."""

from __future__ import annotations

from collections import deque
from copy import deepcopy

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_graph.graph_model import GraphSnapshot

from .constants import DEFAULT_SUPPORT_DEPTH, DEFAULT_MAX_SUPPORT_NODES, RELATION_PRIORITY, SUPPORTED_RELATIONS


def assemble_support_subgraph(
    snapshot: GraphSnapshot,
    candidate_node_id: str,
    *,
    max_nodes: int = DEFAULT_MAX_SUPPORT_NODES,
    max_depth: int = DEFAULT_SUPPORT_DEPTH,
) -> tuple[list[dict], list[dict]]:
    nodes = {node.node_id: model_to_dict(node) for node in snapshot.nodes if getattr(node, "active", True)}
    edges = [model_to_dict(edge) for edge in snapshot.edges if getattr(edge, "active", True)]
    outgoing: dict[str, list[dict]] = {}
    for edge in edges:
        if edge["relation"] not in SUPPORTED_RELATIONS:
            continue
        outgoing.setdefault(edge["source_node_id"], []).append(edge)
    for edge_list in outgoing.values():
        edge_list.sort(key=lambda item: (RELATION_PRIORITY.get(item["relation"], 99), item["target_node_id"], item["edge_id"]))

    selected_nodes = {candidate_node_id}
    selected_edges: list[dict] = []
    queue = deque([(candidate_node_id, 0)])
    seen = {(candidate_node_id, 0)}

    while queue and len(selected_nodes) < max_nodes:
        node_id, depth = queue.popleft()
        if depth >= max_depth:
            continue
        for edge in outgoing.get(node_id, []):
            if len(selected_nodes) >= max_nodes:
                break
            target = edge["target_node_id"]
            if target not in nodes:
                continue
            selected_edges.append(deepcopy(edge))
            selected_nodes.add(target)
            marker = (target, depth + 1)
            if marker not in seen:
                seen.add(marker)
                queue.append((target, depth + 1))

    graph_nodes = [deepcopy(nodes[node_id]) for node_id in sorted(selected_nodes)]
    deduped_edges: list[dict] = []
    seen_edge_ids: set[str] = set()
    for edge in selected_edges:
        if edge["edge_id"] in seen_edge_ids:
            continue
        seen_edge_ids.add(edge["edge_id"])
        deduped_edges.append(edge)
    deduped_edges.sort(key=lambda item: (RELATION_PRIORITY.get(item["relation"], 99), item["source_node_id"], item["target_node_id"], item["edge_id"]))
    return graph_nodes, deduped_edges
