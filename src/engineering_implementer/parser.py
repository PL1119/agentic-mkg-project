"""Parser helpers for engineering implementer outputs."""

from __future__ import annotations

import json
from typing import Any

from .validation import validate_implementation_proposal_document


def parse_implementation_proposal_json(text: str) -> dict[str, Any]:
    document = json.loads(text)
    errors = validate_implementation_proposal_document(document)
    if errors:
        raise ValueError("Invalid implementation proposal:\n- " + "\n- ".join(errors))
    return document
