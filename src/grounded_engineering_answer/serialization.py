"""Serialization helpers for grounded engineering answer artifacts."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.engineering_knowledge import write_json_file


def write_grounded_engineering_answer(document: Any, path: str | Path) -> Path:
    return write_json_file(document, path)


def load_grounded_engineering_answer(path: str | Path) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))
