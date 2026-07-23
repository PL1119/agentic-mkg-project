"""Schema-lite validation for Phase 3B4 promotion artifacts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .constants import SCHEMA_ROOT


def _load_schema(name: str) -> dict[str, Any]:
    return json.loads((SCHEMA_ROOT / name).read_text(encoding="utf-8"))


def _schema_errors(value: Any, rule: dict[str, Any], path: str = "$") -> list[str]:
    errors: list[str] = []
    expected = rule.get("type")
    checks = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
        "number": lambda item: isinstance(item, (int, float)) and not isinstance(item, bool),
        "boolean": lambda item: isinstance(item, bool),
        "null": lambda item: item is None,
    }
    if isinstance(expected, list):
        if not any(_schema_errors(value, {"type": item}, path) == [] for item in expected):
            return [f"{path}: expected one of {expected}, got {type(value).__name__}"]
    elif expected in checks and not checks[expected](value):
        return [f"{path}: expected {expected}, got {type(value).__name__}"]
    if "enum" in rule and value not in rule["enum"]:
        errors.append(f"{path}: {value!r} is not one of {rule['enum']}")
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


def validate_review_packet_document(document: dict[str, Any]) -> list[str]:
    return _schema_errors(document, _load_schema("promotion_review_packet.schema.json"))


def validate_promotion_decision_document(document: dict[str, Any]) -> list[str]:
    return _schema_errors(document, _load_schema("promotion_decision.schema.json"))


def validate_promotion_plan_document(document: dict[str, Any]) -> list[str]:
    return _schema_errors(document, _load_schema("promotion_plan.schema.json"))


def validate_promotion_result_document(document: dict[str, Any]) -> list[str]:
    return _schema_errors(document, _load_schema("promotion_result.schema.json"))
