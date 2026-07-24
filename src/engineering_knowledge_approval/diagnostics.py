"""Diagnostics helpers for Phase 3C3 approval workflows."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from .constants import PROTECTED_PATHS


def _hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def snapshot_protected_paths() -> dict[str, dict[str, Any]]:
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
    changed = []
    all_paths = sorted(set(before) | set(after))
    for path in all_paths:
        if before.get(path) != after.get(path):
            changed.append(path)
    return {
        "before_count": len(before),
        "after_count": len(after),
        "changed_paths": changed,
        "unchanged": not changed,
    }


def build_diagnostics_markdown(summary: dict[str, Any]) -> str:
    lines = [
        "# Phase 3C3 Approval Diagnostics",
        "",
        f"- Real packet generated: {summary.get('real_packet_generated')}",
        f"- Real promotion eligible: {summary.get('real_promotion_eligible')}",
        f"- Synthetic graph version: {summary.get('synthetic_graph_version') or 'none'}",
        f"- Protected paths unchanged: {summary.get('protected_paths_unchanged')}",
    ]
    if summary.get("changed_protected_paths"):
        lines.extend(["", "## Changed protected paths"] + [f"- {item}" for item in summary["changed_protected_paths"]])
    return "\n".join(lines)
