"""Validate the synthesized Codex artifact and deterministically export both MKGs."""

import json

try:
    from .config import CODEX_SYNTHESIZED_DIR
    from .graph_builder import build_and_save_flat_graph
    from .tree_graph_builder import build_and_save_tree_graph
    from .validate_codex_outputs import validate_stage
    from .visualization import visualize_graphs
except ImportError:
    from config import CODEX_SYNTHESIZED_DIR
    from graph_builder import build_and_save_flat_graph
    from tree_graph_builder import build_and_save_tree_graph
    from validate_codex_outputs import validate_stage
    from visualization import visualize_graphs


def main() -> None:
    _, errors = validate_stage("synthesis")
    if errors:
        raise ValueError("Synthesis validation failed:\n- " + "\n- ".join(errors))

    source = CODEX_SYNTHESIZED_DIR / "synthesized_mkg.json"
    synthesized = json.loads(source.read_text(encoding="utf-8"))
    graph_dir = CODEX_SYNTHESIZED_DIR / "graphs"

    flat_graph = build_and_save_flat_graph(synthesized, output_dir=graph_dir)
    tree_graph = build_and_save_tree_graph(synthesized, output_dir=graph_dir)
    visualize_graphs(flat_graph, tree_graph, output_dir=graph_dir)

    print(f"Codex graph artifacts written to {graph_dir}")


if __name__ == "__main__":
    main()
