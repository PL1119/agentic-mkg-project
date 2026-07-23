"""Validation for grounded engineering answer artifacts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.validate_codex_outputs import _schema_errors

from .constants import SCHEMA_ROOT


def _load_schema(name: str) -> dict[str, Any]:
    return json.loads((SCHEMA_ROOT / name).read_text(encoding="utf-8"))


def validate_engineering_answer_request(document: dict[str, Any]) -> list[str]:
    return [f"request {error}" for error in _schema_errors(document, _load_schema("engineering_answer_request.schema.json"))]


def validate_grounded_claim_document(document: dict[str, Any]) -> list[str]:
    return [f"claim {error}" for error in _schema_errors(document, _load_schema("grounded_claim.schema.json"))]


def validate_implementation_plan_document(document: dict[str, Any]) -> list[str]:
    errors = [f"implementation_plan {error}" for error in _schema_errors(document, _load_schema("implementation_plan.schema.json"))]
    if document.get("executable") is not False:
        errors.append("implementation_plan executable must be false")
    return errors


def validate_grounded_engineering_answer_document(document: dict[str, Any]) -> list[str]:
    return [f"answer {error}" for error in _schema_errors(document, _load_schema("grounded_engineering_answer.schema.json"))]
