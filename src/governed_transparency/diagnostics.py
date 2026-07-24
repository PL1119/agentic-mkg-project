"""Diagnostics and checksum helpers for Phase 3C4 transparency."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any


PROTECTED_PATHS = [
    Path("src/graph_retrieval.py"),
    Path("src/grounded_answer.py"),
    Path("src/engineering_graph_retrieval"),
    Path("src/grounded_engineering_answer"),
    Path("src/engineering_implementer"),
    Path("src/engineering_implementation_verifier"),
    Path("src/engineering_knowledge_graph"),
    Path("app/streamlit_app.py"),
    Path("app/streamlit_engineering.py"),
    Path("outputs/engineering_knowledge_graph"),
    Path("outputs/engineering_graph_retrieval/results"),
    Path("outputs/grounded_engineering_answer/answers"),
]


def _hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def snapshot_protected_files() -> dict[str, dict[str, Any]]:
    snapshot: dict[str, dict[str, Any]] = {}
    for root in PROTECTED_PATHS:
        if not root.exists():
            continue
        if root.is_file():
            snapshot[str(root)] = {"sha256": _hash_file(root), "size_bytes": root.stat().st_size}
            continue
        for path in sorted(root.rglob("*")):
            if path.is_file():
                snapshot[str(path)] = {"sha256": _hash_file(path), "size_bytes": path.stat().st_size}
    return snapshot


def compare_snapshots(before: dict[str, dict[str, Any]], after: dict[str, dict[str, Any]]) -> dict[str, Any]:
    changed_paths = sorted(path for path in set(before) | set(after) if before.get(path) != after.get(path))
    return {
        "changed_paths": changed_paths,
        "unchanged": not changed_paths,
        "before_count": len(before),
        "after_count": len(after),
    }
