"""Snapshot versioning helpers for the engineering-knowledge graph."""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict, write_json_file

from .constants import GRAPH_OUTPUT_ROOT
from .graph_model import GraphSnapshot, GraphVersionManifest


def compute_snapshot_checksum(snapshot: GraphSnapshot | dict[str, Any]) -> str:
    payload = model_to_dict(snapshot)
    text = json.dumps(payload, ensure_ascii=True, separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def list_graph_versions(output_root: Path | None = None) -> list[str]:
    root = output_root or GRAPH_OUTPUT_ROOT
    snapshots_dir = root / "snapshots"
    versions = [path.name for path in snapshots_dir.iterdir() if path.is_dir()] if snapshots_dir.exists() else []
    return sorted(versions)


def next_graph_version(output_root: Path | None = None) -> str:
    versions = list_graph_versions(output_root=output_root)
    if not versions:
        return "engineering_graph_v0001"
    current = max(int(item.rsplit("v", 1)[1]) for item in versions)
    return f"engineering_graph_v{current + 1:04d}"


def write_snapshot_bundle(
    *,
    output_root: Path,
    snapshot: GraphSnapshot,
    manifest: GraphVersionManifest,
    additional_files: dict[str, Path] | None = None,
) -> Path:
    version_dir = output_root / "snapshots" / manifest.graph_version
    version_dir.mkdir(parents=True, exist_ok=True)
    write_json_file(snapshot, version_dir / "snapshot.json")
    write_json_file(manifest, version_dir / "manifest.json")
    if additional_files:
        for name, source_path in additional_files.items():
            shutil.copy2(source_path, version_dir / name)
    current_dir = output_root / "current"
    current_dir.mkdir(parents=True, exist_ok=True)
    for existing in current_dir.glob("*"):
        if existing.is_file():
            existing.unlink()
    for item in version_dir.glob("*"):
        if item.is_file():
            shutil.copy2(item, current_dir / item.name)
    return version_dir


def rollback_to_version(graph_version: str, *, output_root: Path | None = None) -> Path:
    root = output_root or GRAPH_OUTPUT_ROOT
    version_dir = root / "snapshots" / graph_version
    if not version_dir.exists():
        raise FileNotFoundError(f"Unknown graph version {graph_version}")
    current_dir = root / "current"
    current_dir.mkdir(parents=True, exist_ok=True)
    for existing in current_dir.glob("*"):
        if existing.is_file():
            existing.unlink()
    for item in version_dir.glob("*"):
        if item.is_file():
            shutil.copy2(item, current_dir / item.name)
    return current_dir
