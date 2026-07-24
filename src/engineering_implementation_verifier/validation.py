"""Validation helpers for Phase 3C2 verification artifacts."""

from __future__ import annotations

import json
from typing import Any

from src.validate_codex_outputs import _schema_errors

from .constants import SCHEMA_ROOT


def _load_schema(name: str) -> dict[str, Any]:
    return json.loads((SCHEMA_ROOT / name).read_text(encoding="utf-8"))


def validate_verification_packet(document: dict[str, Any]) -> list[str]:
    return [f"packet {error}" for error in _schema_errors(document, _load_schema("verification_packet.schema.json"))]


def validate_verification_result(document: dict[str, Any]) -> list[str]:
    errors = [f"result {error}" for error in _schema_errors(document, _load_schema("verification_result.schema.json"))]
    if document.get("authoritative") is not False:
        errors.append("result authoritative must be false")
    if document.get("executable") is not False:
        errors.append("result executable must be false")
    return errors


def validate_revision_request(document: dict[str, Any]) -> list[str]:
    errors = [f"revision_request {error}" for error in _schema_errors(document, _load_schema("revision_request.schema.json"))]
    if document.get("authoritative") is not False:
        errors.append("revision_request authoritative must be false")
    return errors
