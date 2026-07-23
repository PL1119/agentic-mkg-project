"""Conservative deduplication helpers for engineering-knowledge materialization."""

from __future__ import annotations

from typing import Any


def _semantic_node_view(document: dict[str, Any]) -> dict[str, Any]:
    return {
        "node_id": document.get("node_id"),
        "node_type": document.get("node_type"),
        "label": document.get("label"),
        "attributes": document.get("attributes", {}),
        "source_record_ids": document.get("source_record_ids", []),
        "evidence_ids": document.get("evidence_ids", []),
        "provenance": document.get("provenance", {}),
        "verification_status": document.get("verification_status"),
        "lifecycle_status": document.get("lifecycle_status"),
        "active": document.get("active", True),
    }


def _semantic_edge_view(document: dict[str, Any]) -> dict[str, Any]:
    return {
        "edge_id": document.get("edge_id"),
        "source_node_id": document.get("source_node_id"),
        "target_node_id": document.get("target_node_id"),
        "relation": document.get("relation"),
        "attributes": document.get("attributes", {}),
        "source_record_ids": document.get("source_record_ids", []),
        "evidence_ids": document.get("evidence_ids", []),
        "provenance": document.get("provenance", {}),
        "verification_status": document.get("verification_status"),
        "active": document.get("active", True),
    }


def detect_exact_node_duplicate(existing_nodes: dict[str, dict[str, Any]], candidate: dict[str, Any]) -> bool:
    existing = existing_nodes.get(candidate["node_id"])
    return bool(existing and _semantic_node_view(existing) == _semantic_node_view(candidate))


def detect_exact_edge_duplicate(existing_edges: dict[str, dict[str, Any]], candidate: dict[str, Any]) -> bool:
    existing = existing_edges.get(candidate["edge_id"])
    return bool(existing and _semantic_edge_view(existing) == _semantic_edge_view(candidate))


def find_potential_duplicate_signals(candidate_record: dict[str, Any], existing_equation_nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    signals: list[dict[str, Any]] = []
    normalized_equation = str(candidate_record.get("normalized_equation") or "").strip()
    canonical_key = candidate_record.get("canonical_equation_key")
    source_record_id = candidate_record.get("record_id")
    source_paper_id = candidate_record.get("source_scope", {}).get("paper_id")
    for node in existing_equation_nodes:
        attrs = node.get("attributes", {})
        if node.get("source_record_ids") == [source_record_id]:
            continue
        if canonical_key and attrs.get("canonical_equation_key") == canonical_key:
            signals.append({"signal": "canonical_equation_key_match", "existing_node_id": node["node_id"]})
        if normalized_equation and attrs.get("normalized_equation") == normalized_equation and attrs.get("paper_id") != source_paper_id:
            signals.append({"signal": "cross_paper_equation_similarity", "existing_node_id": node["node_id"]})
    return signals
