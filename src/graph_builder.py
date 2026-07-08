import json
import pandas as pd
import networkx as nx

try:
    from .config import GRAPH_DIR
except ImportError:
    from config import GRAPH_DIR


def build_flat_graph(synthesized: dict) -> nx.MultiDiGraph:
    G = nx.MultiDiGraph()

    for entity in synthesized.get("entities", []):
        node_id = entity["name"]
        label = entity.get("node_name", node_id)
        G.add_node(
            node_id,
            type=entity["type"],
            label=label,
            node_name=label,
            description=entity.get("description", ""),
            papers=";".join(map(str, entity.get("papers", []))),
            pages=";".join(map(str, entity.get("pages", []))),
        )

    for triple in synthesized.get("triples", []):
        if triple["source"] not in G:
            G.add_node(triple["source"], type=triple["source_type"], label=triple["source"], node_name=triple["source"])
        if triple["target"] not in G:
            G.add_node(triple["target"], type=triple["target_type"], label=triple["target"], node_name=triple["target"])

        G.add_edge(
            triple["source"],
            triple["target"],
            relation=triple["relation"],
            evidence=triple.get("evidence", ""),
            paper_ids=";".join(map(str, triple.get("paper_ids", []))),
            pages=";".join(map(str, triple.get("pages", []))),
        )

    return G


def save_graph(G: nx.MultiDiGraph, name: str, output_dir=None):
    output_dir = output_dir or GRAPH_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    graphml_path = output_dir / f"{name}.graphml"
    nodes_path = output_dir / f"{name}_nodes.csv"
    edges_path = output_dir / f"{name}_edges.csv"

    nx.write_graphml(G, graphml_path)

    nodes = [
        {"node": n, **data}
        for n, data in G.nodes(data=True)
    ]

    edges = [
        {"source": u, "target": v, **data}
        for u, v, key, data in G.edges(keys=True, data=True)
    ]

    pd.DataFrame(nodes).to_csv(nodes_path, index=False)
    pd.DataFrame(edges).to_csv(edges_path, index=False)

    print(f"Saved graph: {graphml_path}")
    print(f"Saved nodes: {nodes_path}")
    print(f"Saved edges: {edges_path}")


def build_and_save_flat_graph(synthesized: dict, output_dir=None):
    G = build_flat_graph(synthesized)
    save_graph(G, "flat_agentic_mkg", output_dir=output_dir)
    print("Flat graph nodes:", G.number_of_nodes())
    print("Flat graph edges:", G.number_of_edges())
    return G
