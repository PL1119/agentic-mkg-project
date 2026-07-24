"""Serialization helpers for governed transparency session artifacts."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.engineering_knowledge import write_json_file


def write_json_document(document: Any, path: str | Path) -> Path:
    return write_json_file(document, path)


def write_markdown(text: str, path: str | Path) -> Path:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target
