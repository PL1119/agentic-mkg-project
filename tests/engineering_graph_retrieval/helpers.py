from __future__ import annotations

import hashlib
import tempfile
from pathlib import Path

from src.engineering_knowledge_graph.constants import APPLY_MODE
from src.engineering_knowledge_graph.materializer import build_synthetic_inputs, run_engineering_graph_materialization


def build_temp_synthetic_graph() -> Path:
    root = Path(tempfile.mkdtemp(prefix="phase3b1_graph_"))
    run_engineering_graph_materialization(
        output_root=root,
        mode=APPLY_MODE,
        input_items=build_synthetic_inputs(),
        run_label="phase3b1_test_graph",
    )
    return root


def sha256_tree(root: Path) -> dict[str, str]:
    if not root.exists():
        return {}
    hashes: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            hashes[str(path.relative_to(root))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashes
