from __future__ import annotations

import hashlib
import json
from pathlib import Path


def load_result(name: str) -> dict:
    path = Path("outputs/engineering_graph_retrieval/results") / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def sha256_tree(root: Path) -> dict[str, str]:
    if not root.exists():
        return {}
    hashes: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            hashes[str(path.relative_to(root))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashes
