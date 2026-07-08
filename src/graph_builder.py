import json
import pandas as pd
import networkx as nx

try:
    from .config import GRAPH_DIR
except ImportError:
    from config import GRAPH_DIR


def build_node_title(node_id: str, node_type: str, data: dict) -> str:
    parts = [
        f"Display Label: {data.get('label', node_id)}",
        f"Internal ID: {node_id}",
        f"Type: {node_type}",
    ]
    if data.get("description"):
        parts.append(f"Description: {data['description']}")
    if data.get("papers"):
        parts.append(f"Papers: {data['papers']}")
    if data.get("pages"):
        parts.append(f"Pages: {data['pages']}")
    return "<br>".join(parts)


def build_flat_graph(synthesized: dict) -> nx.MultiDiGraph:
    G = nx.MultiDiGraph()

    for entity in synthesized.get("entities", []):
        node_id = entity["name"]
        label = entity.get("node_name", node_id)
        papers = ";".join(map(str, entity.get("papers", [])))
        pages = ";".join(map(str, entity.get("pages", [])))
        node_data = {
            "type": entity["type"],
            "label": label,
            "display_label": label,
            "node_name": label,
            "internal_id": node_id,
            "description": entity.get("description", ""),
            "papers": papers,
            "pages": pages,
        }
        G.add_node(
            node_id,
            **node_data,
            title=build_node_title(node_id, entity["type"], node_data),
        )

    for triple in synthesized.get("triples", []):
        if triple["source"] not in G:
            node_data = {
                "type": triple["source_type"],
                "label": triple["source"],
                "display_label": triple["source"],
                "node_name": triple["source"],
                "internal_id": triple["source"],
                "description": "",
                "papers": ";".join(map(str, triple.get("paper_ids", []))),
                "pages": ";".join(map(str, triple.get("pages", []))),
            }
            G.add_node(
                triple["source"],
                **node_data,
                title=build_node_title(triple["source"], triple["source_type"], node_data),
            )
        if triple["target"] not in G:
            node_data = {
                "type": triple["target_type"],
                "label": triple["target"],
                "display_label": triple["target"],
                "node_name": triple["target"],
                "internal_id": triple["target"],
                "description": "",
                "papers": ";".join(map(str, triple.get("paper_ids", []))),
                "pages": ";".join(map(str, triple.get("pages", []))),
            }
            G.add_node(
                triple["target"],
                **node_data,
                title=build_node_title(triple["target"], triple["target_type"], node_data),
            )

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
        {"id": n, "node": n, "display_label": data.get("label", n), **data}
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
