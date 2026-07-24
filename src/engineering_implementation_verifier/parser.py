"""Parser helpers for Phase 3C2 verification outputs."""

from __future__ import annotations

import json
from typing import Any

from .validation import validate_revision_request, validate_verification_result


def parse_verification_result_json(text: str) -> dict[str, Any]:
    document = json.loads(text)
    errors = validate_verification_result(document)
    if errors:
        raise ValueError("Invalid verification result:\n- " + "\n- ".join(errors))
    return document


def parse_revision_request_json(text: str) -> dict[str, Any]:
    document = json.loads(text)
    errors = validate_revision_request(document)
    if errors:
        raise ValueError("Invalid revision request:\n- " + "\n- ".join(errors))
    return document
