"""Serialization helpers for Phase 3B4 artifacts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict, write_json_file


def write_json_document(document: Any, path: str | Path) -> Path:
    return write_json_file(document, path)


def write_markdown(text: str, path: str | Path) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target


def load_json_document(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def as_document(value: Any) -> Any:
    return model_to_dict(value)
