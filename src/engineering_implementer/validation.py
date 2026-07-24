"""Validation helpers for engineering implementer artifacts."""

from __future__ import annotations

import json
from typing import Any

from src.validate_codex_outputs import _schema_errors

from .constants import SCHEMA_ROOT


def _load_schema(name: str) -> dict[str, Any]:
    return json.loads((SCHEMA_ROOT / name).read_text(encoding="utf-8"))


def validate_implementer_request(document: dict[str, Any]) -> list[str]:
    return [f"request {error}" for error in _schema_errors(document, _load_schema("implementer_request.schema.json"))]


def validate_implementer_input_packet(document: dict[str, Any]) -> list[str]:
    return [f"packet {error}" for error in _schema_errors(document, _load_schema("implementer_input_packet.schema.json"))]


def validate_implementation_proposal_document(document: dict[str, Any]) -> list[str]:
    errors = [f"proposal {error}" for error in _schema_errors(document, _load_schema("implementation_proposal.schema.json"))]
    if document.get("executable") is not False:
        errors.append("proposal executable must be false")
    if document.get("authoritative") is not False:
        errors.append("proposal authoritative must be false")
    return errors
