from __future__ import annotations

import hashlib
import json
from pathlib import Path


def load_result(name: str) -> dict:
    path = Path("outputs/engineering_graph_retrieval/results") / f"{name}.json"
    return json.loads(path.read_text(encoding="utf-8"))


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()
