"""Validate the synthesized Codex artifact and deterministically export both MKGs."""

import json

try:
    from .config import CODEX_ANALYSIS_DIR, CODEX_SYNTHESIZED_DIR, CODEX_VERIFIED_DIR
    from .connection_analysis import merge_connections_into_synthesized
    from .graph_builder import build_and_save_flat_graph
    from .tree_graph_builder import build_and_save_tree_graph
    from .validate_codex_outputs import validate_stage
    from .visualization import visualize_graphs
except ImportError:
    from config import CODEX_ANALYSIS_DIR, CODEX_SYNTHESIZED_DIR, CODEX_VERIFIED_DIR
    from connection_analysis import merge_connections_into_synthesized
    from graph_builder import build_and_save_flat_graph
    from tree_graph_builder import build_and_save_tree_graph
    from validate_codex_outputs import validate_stage
    from visualization import visualize_graphs


def load_verified_equation_map() -> dict[str, dict]:
    equation_map = {}
    for path in sorted(CODEX_VERIFIED_DIR.glob("*_verified.json")):
        document = json.loads(path.read_text(encoding="utf-8"))
        extraction = document.get("verified_extraction", {})
        for equation in extraction.get("equations", []):
            equation_id = equation.get("id")
            if equation_id:
                equation_map[equation_id] = equation
    return equation_map


def enrich_synthesized_equations(synthesized: dict) -> dict:
    equation_map = load_verified_equation_map()
    if not equation_map:
        return synthesized

    for paper in synthesized.get("hierarchy", []):
        for section in paper.get("sections", []):
            for equation in section.get("equations", []):
                source = equation_map.get(equation.get("id", ""))
                if not source:
                    continue
                if source.get("latex") and not equation.get("latex"):
                    equation["latex"] = source["latex"]
                if source.get("computes") and not equation.get("computes"):
                    equation["computes"] = source["computes"]
    return synthesized


def main() -> None:
    _, errors = validate_stage("synthesis")
    if errors:
        raise ValueError("Synthesis validation failed:\n- " + "\n- ".join(errors))

    source = CODEX_SYNTHESIZED_DIR / "synthesized_mkg.json"
    synthesized = json.loads(source.read_text(encoding="utf-8"))
    analysis_path = CODEX_ANALYSIS_DIR / "connection_analysis.json"
    if analysis_path.exists():
        analysis = json.loads(analysis_path.read_text(encoding="utf-8"))
        synthesized = merge_connections_into_synthesized(synthesized, analysis)
    synthesized = enrich_synthesized_equations(synthesized)
    graph_dir = CODEX_SYNTHESIZED_DIR / "graphs"

    flat_graph = build_and_save_flat_graph(synthesized, output_dir=graph_dir)
    tree_graph = build_and_save_tree_graph(synthesized, output_dir=graph_dir)
    visualize_graphs(flat_graph, tree_graph, output_dir=graph_dir)

    print(f"Codex graph artifacts written to {graph_dir}")


if __name__ == "__main__":
    main()
