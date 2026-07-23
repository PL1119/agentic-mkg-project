"""Validation helpers for engineering-knowledge graph materialization."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict

from .constants import PROJECT_ROOT
from .edge_models import generate_graph_edge_id
from .graph_model import GraphSnapshot
from .node_models import generate_graph_node_id


SCHEMA_DIR = PROJECT_ROOT / "schemas" / "engineering_knowledge_graph"


def load_schema(name: str) -> dict[str, Any]:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def _schema_errors(value: Any, rule: dict[str, Any], path: str = "$") -> list[str]:
    errors: list[str] = []
    expected = rule.get("type")
    type_checks = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
        "number": lambda item: isinstance(item, (int, float)) and not isinstance(item, bool),
        "boolean": lambda item: isinstance(item, bool),
        "null": lambda item: item is None,
    }
    if isinstance(expected, list):
        if not any(type_checks[name](value) for name in expected if name in type_checks):
            return [f"{path}: expected one of {expected}, got {type(value).__name__}"]
    elif expected in type_checks and not type_checks[expected](value):
        return [f"{path}: expected {expected}, got {type(value).__name__}"]
    if "enum" in rule and value not in rule["enum"]:
        errors.append(f"{path}: {value!r} is not one of {rule['enum']}")
    if isinstance(value, str) and len(value) < rule.get("minLength", 0):
        errors.append(f"{path}: string is shorter than {rule['minLength']}")
    if isinstance(value, dict):
        for name in rule.get("required", []):
            if name not in value:
                errors.append(f"{path}: missing required property {name!r}")
        for name, child_rule in rule.get("properties", {}).items():
            if name in value:
                errors.extend(_schema_errors(value[name], child_rule, f"{path}.{name}"))
    if isinstance(value, list) and "items" in rule:
        for index, item in enumerate(value):
            errors.extend(_schema_errors(item, rule["items"], f"{path}[{index}]"))
    return errors


def validate_json_document(document: dict[str, Any], schema_name: str) -> list[str]:
    return _schema_errors(document, load_schema(schema_name))


def validate_graph_node_document(document: dict[str, Any]) -> list[str]:
    errors = validate_json_document(document, "graph_node.schema.json")
    if not document.get("node_id"):
        errors.append("node_id is required")
    return errors


def validate_graph_edge_document(document: dict[str, Any]) -> list[str]:
    errors = validate_json_document(document, "graph_edge.schema.json")
    if not document.get("edge_id"):
        errors.append("edge_id is required")
    return errors


def validate_graph_snapshot_document(document: dict[str, Any]) -> list[str]:
    return validate_json_document(document, "graph_snapshot.schema.json")


def validate_change_plan_document(document: dict[str, Any]) -> list[str]:
    return validate_json_document(document, "graph_change_plan.schema.json")


def validate_pending_item_document(document: dict[str, Any]) -> list[str]:
    return validate_json_document(document, "pending_item.schema.json")


def validate_snapshot_integrity(snapshot: GraphSnapshot | dict[str, Any]) -> list[str]:
    document = model_to_dict(snapshot)
    errors = validate_graph_snapshot_document(document)
    node_ids = set()
    for node in document.get("nodes", []):
        if node["node_id"] in node_ids:
            errors.append(f"duplicate node_id {node['node_id']}")
        node_ids.add(node["node_id"])
    edge_ids = set()
    for edge in document.get("edges", []):
        if edge["edge_id"] in edge_ids:
            errors.append(f"duplicate edge_id {edge['edge_id']}")
        edge_ids.add(edge["edge_id"])
        if edge["source_node_id"] not in node_ids or edge["target_node_id"] not in node_ids:
            errors.append(f"edge {edge['edge_id']} references missing nodes")
    return errors
