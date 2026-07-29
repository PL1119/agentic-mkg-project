from __future__ import annotations

import hashlib
import tempfile
from pathlib import Path

from src.engineering_knowledge_approval.workflow import run_phase3c3_workflow


def build_temp_synthetic_graph() -> Path:
    root = Path(tempfile.mkdtemp(prefix="phase3b1_graph_")) / "approval"
    run_phase3c3_workflow(root)
    return root / "synthetic_evaluation" / "graph"


def sha256_tree(root: Path) -> dict[str, str]:
    if not root.exists():
        return {}
    hashes: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            hashes[str(path.relative_to(root))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashes
