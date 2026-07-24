"""Serialization helpers for Phase 3C2 verification artifacts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.engineering_knowledge import write_json_file


def write_verification_document(document: Any, path: str | Path) -> Path:
    return write_json_file(document, path)


def load_verification_document(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))
