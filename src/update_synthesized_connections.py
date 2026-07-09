"""Merge analyzed cross-paper connections into the synthesized MKG triples."""

import json

try:
    from .config import CODEX_ANALYSIS_DIR, CODEX_SYNTHESIZED_DIR
    from .connection_analysis import merge_connections_into_synthesized
except ImportError:
    from config import CODEX_ANALYSIS_DIR, CODEX_SYNTHESIZED_DIR
    from connection_analysis import merge_connections_into_synthesized


def main() -> None:
    synthesized_path = CODEX_SYNTHESIZED_DIR / "synthesized_mkg.json"
    analysis_path = CODEX_ANALYSIS_DIR / "connection_analysis.json"

    synthesized = json.loads(synthesized_path.read_text(encoding="utf-8"))
    analysis = json.loads(analysis_path.read_text(encoding="utf-8"))

    before = len(synthesized.get("triples", []))
    updated = merge_connections_into_synthesized(synthesized, analysis)
    after = len(updated.get("triples", []))

    synthesized_path.write_text(json.dumps(updated, indent=2), encoding="utf-8")
    print(f"Merged {after - before} cross-paper connection(s) into {synthesized_path}")


if __name__ == "__main__":
    main()
