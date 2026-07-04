import networkx as nx
import pandas as pd

from config import GRAPH_DIR
from ontology import TREE_GROUPS


def type_to_group(entity_type: str) -> str:
    for group, types in TREE_GROUPS.items():
        if entity_type in types:
            return group
    return "related"


def build_tree_graph(synthesized: dict) -> nx.DiGraph:
    G = nx.DiGraph()

    paper_nodes = {}

    for triple in synthesized.get("triples", []):
        paper_ids = triple.get("paper_ids", []) or ["unknown_paper"]
        pages = triple.get("pages", []) or ["unknown_page"]

        for paper_id in paper_ids:
            paper_node = str(paper_id)
            if paper_node not in paper_nodes:
                G.add_node(paper_node, type="Paper", layer=0, label=paper_node)
                paper_nodes[paper_node] = True

            page_node = f"{paper_node}_page_{pages[0]}"
            G.add_node(page_node, type="Page", layer=1, label=f"Page {pages[0]}")
            G.add_edge(paper_node, page_node, relation="contains_page")

            source = triple["source"]
            target = triple["target"]
            source_type = triple["source_type"]
            target_type = triple["target_type"]

            if source_type in ["Equation", "Model"]:
                equation_node = source
            elif target_type in ["Equation", "Model"]:
                equation_node = target
            else:
                equation_node = f"{paper_node}_concepts"

            G.add_node(equation_node, type="Equation", layer=2, label=equation_node)
            G.add_edge(page_node, equation_node, relation="contains_equation")

            group = type_to_group(target_type)
            group_node = f"{equation_node}_{group}"

            G.add_node(group_node, type="TreeGroup", layer=3, label=group)
            G.add_edge(equation_node, group_node, relation=f"has_{group}")

            G.add_node(target, type=target_type, layer=4, label=target)
            G.add_edge(group_node, target, relation=triple["relation"])

            if source_type not in ["Equation", "Model"]:
                source_group = type_to_group(source_type)
                source_group_node = f"{equation_node}_{source_group}"

                G.add_node(source_group_node, type="TreeGroup", layer=3, label=source_group)
                G.add_edge(equation_node, source_group_node, relation=f"has_{source_group}")

                G.add_node(source, type=source_type, layer=4, label=source)
                G.add_edge(source_group_node, source, relation=triple["relation"])

    return G


def save_tree_graph(G: nx.DiGraph):
    graphml_path = GRAPH_DIR / "tree_agentic_mkg.graphml"
    nodes_path = GRAPH_DIR / "tree_agentic_mkg_nodes.csv"
    edges_path = GRAPH_DIR / "tree_agentic_mkg_edges.csv"

    nx.write_graphml(G, graphml_path)

    nodes = [{"node": n, **d} for n, d in G.nodes(data=True)]
    edges = [{"source": u, "target": v, **d} for u, v, d in G.edges(data=True)]

    pd.DataFrame(nodes).to_csv(nodes_path, index=False)
    pd.DataFrame(edges).to_csv(edges_path, index=False)

    print(f"Saved tree graph: {graphml_path}")
    print(f"Tree nodes: {G.number_of_nodes()}")
    print(f"Tree edges: {G.number_of_edges()}")


def build_and_save_tree_graph(synthesized: dict):
    G = build_tree_graph(synthesized)
    save_tree_graph(G)
    return G
