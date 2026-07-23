"""Serialization helpers for engineering retrieval outputs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict, write_json_file


def write_retrieval_json(document: Any, path: str | Path) -> Path:
    return write_json_file(document, path)


def load_retrieval_result(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def explain_retrieval_result(result: dict[str, Any]) -> str:
    query = result.get("query", {}).get("natural_language_query", "")
    count = result.get("eligible_candidate_count", 0)
    top_name = None
    candidates = result.get("candidates", [])
    if candidates:
        top_name = candidates[0].get("candidate_name")
    if count == 0:
        return f"No eligible governed engineering candidates were available for query: {query}"
    return f"Retrieved {count} eligible governed engineering candidates for query: {query}. Top candidate: {top_name}."


def model_document(model: Any) -> dict[str, Any]:
    return model_to_dict(model)
