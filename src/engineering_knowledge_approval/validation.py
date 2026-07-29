"""Schema-lite validation for Phase 3C3 approval artifacts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .constants import (
    DISALLOWED_HUMAN_REVIEWER_TOKENS,
    REAL_MODE,
    REQUIRED_CONFIRMATION_TEXT,
    SCHEMA_ROOT,
    SYNTHETIC_MODE,
)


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


def _is_placeholder(value: Any) -> bool:
    if not isinstance(value, str):
        return False
    normalized = value.strip()
    return normalized in {"", "REQUIRED", "REQUIRED_DECISION_ID", "REQUIRED_REVIEWER_NAME", "REQUIRED_REVIEWER_ROLE", "REQUIRED_ISO8601_TIMESTAMP", "REQUIRED_EXPLICIT_CONFIRMATION"} or normalized.startswith("REQUIRED_")


def _subset_errors(approved: list[str], allowed: list[str], *, field_name: str) -> list[str]:
    allowed_set = {item for item in allowed if item}
    invalid = [item for item in approved if item and item not in allowed_set]
    if not invalid:
        return []
    return [f"{field_name} contains unsupported values: {invalid}"]


def _matches_limited_approval_option(document: dict[str, Any], packet: dict[str, Any]) -> bool:
    approved_limitations = set(document.get("approved_limitations", []))
    required_warnings = set(document.get("required_warnings", []))
    blocking_items = set(document.get("blocking_items", []))
    for option in packet.get("scientifically_defensible_approve_with_limitations_options", []):
        if not option.get("promotion_eligible_now"):
            continue
        option_limitations = set(option.get("approved_limitations", []))
        option_warnings = set(option.get("required_warnings", []))
        option_blockers = set(option.get("still_blocked_by", []))
        if (
            blocking_items == option_blockers
            and option_limitations.issubset(approved_limitations)
            and option_warnings.issubset(required_warnings)
        ):
            return True
    return False


def _normalized_identity(value: Any) -> str:
    return " ".join(str(value or "").strip().lower().split())


def _automated_identity_error(field_name: str, value: Any) -> str | None:
    normalized = _normalized_identity(value)
    if not normalized:
        return None
    for token in DISALLOWED_HUMAN_REVIEWER_TOKENS:
        if token in normalized:
            return f"{field_name} must identify an explicit human reviewer and may not use automated identity {value!r}"
    return None


def validate_human_approval_packet(document: dict[str, Any]) -> list[str]:
    return _schema_errors(document, _load_schema("human_approval_packet.schema.json"))


def validate_human_approval_decision(document: dict[str, Any], *, packet: dict[str, Any] | None = None, mode: str = REAL_MODE) -> list[str]:
    errors = _schema_errors(document, _load_schema("human_approval_decision.schema.json"))
    if _is_placeholder(document.get("decision_id")):
        errors.append("decision_id must be completed explicitly by a human reviewer")
    for field in ("reviewer_name", "reviewer_role", "decision_timestamp", "rationale"):
        if _is_placeholder(document.get(field)):
            errors.append(f"{field} must be completed explicitly by a human reviewer")
    for field in ("reviewer_name", "reviewer_role"):
        automated_error = _automated_identity_error(field, document.get(field))
        if automated_error:
            errors.append(automated_error)
    if document.get("explicit_confirmation") != REQUIRED_CONFIRMATION_TEXT:
        errors.append("explicit_confirmation must match the required confirmation text exactly")
    if document.get("authoritative") is not True:
        errors.append("authoritative must be true for a completed human decision")
    if packet is None:
        return errors

    if document.get("approval_packet_id") != packet.get("approval_packet_id"):
        errors.append("approval_packet_id does not match the referenced packet")
    if document.get("candidate_record_id") != packet.get("candidate_record_id"):
        errors.append("candidate_record_id does not match the referenced packet")
    if document.get("packet_signature") != packet.get("packet_signature"):
        errors.append("packet_signature does not match the referenced packet")
    if mode == REAL_MODE and packet.get("data_mode") == SYNTHETIC_MODE:
        errors.append("synthetic approvals are not allowed in real mode")
    blocking_items = [item for item in packet.get("blocking_issues", []) if isinstance(item, dict) and item.get("severity") == "blocking"]
    if document.get("decision") == "APPROVE" and blocking_items:
        errors.append("APPROVE cannot bypass unresolved blocking issues")
    if document.get("decision") == "APPROVE_WITH_LIMITATIONS" and blocking_items and not _matches_limited_approval_option(document, packet):
        errors.append("APPROVE_WITH_LIMITATIONS with unresolved blocking issues must match a promotion-eligible limited approval option")
    if document.get("decision") == "APPROVE_WITH_LIMITATIONS" and not document.get("approved_limitations"):
        errors.append("APPROVE_WITH_LIMITATIONS requires approved_limitations")
    if document.get("decision") == "REQUEST_REVISION":
        requested_revisions = [item for item in document.get("requested_revisions", []) if isinstance(item, str) and item.strip()]
        if not requested_revisions:
            errors.append("REQUEST_REVISION requires at least one requested_revisions entry")
    if document.get("decision") == "APPROVE" and packet.get("required_warning_candidates"):
        if any(item not in document.get("required_warnings", []) for item in packet.get("required_warning_candidates", [])):
            errors.append("APPROVE must preserve all required warnings from the packet")
    if document.get("decision") == "APPROVE_WITH_LIMITATIONS":
        for item in packet.get("required_warning_candidates", []):
            if item not in document.get("required_warnings", []):
                errors.append("APPROVE_WITH_LIMITATIONS must preserve all required warnings from the packet")
    approved_applicability = document.get("approved_applicability", {})
    packet_applicability = packet.get("allowed_applicability", {})
    errors.extend(_subset_errors(approved_applicability.get("materials", []), packet_applicability.get("materials", []), field_name="approved_applicability.materials"))
    errors.extend(_subset_errors(approved_applicability.get("regimes", []), packet_applicability.get("regimes", []), field_name="approved_applicability.regimes"))
    errors.extend(_subset_errors(approved_applicability.get("operating_conditions", []), packet_applicability.get("operating_conditions", []), field_name="approved_applicability.operating_conditions"))
    for item in document.get("required_warnings", []):
        if not isinstance(item, str) or not item.strip():
            errors.append("required_warnings must contain only non-empty strings")
    for item in document.get("approved_limitations", []):
        if not isinstance(item, str) or not item.strip():
            errors.append("approved_limitations must contain only non-empty strings")
    for item in document.get("requested_revisions", []):
        if not isinstance(item, str) or not item.strip():
            errors.append("requested_revisions must contain only non-empty strings")
    return errors


def validate_approval_result(document: dict[str, Any]) -> list[str]:
    return _schema_errors(document, _load_schema("approval_result.schema.json"))
