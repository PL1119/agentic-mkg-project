import networkx as nx
import pandas as pd

try:
    from .config import GRAPH_DIR
    from .ontology import TREE_GROUPS
except ImportError:
    from config import GRAPH_DIR
    from ontology import TREE_GROUPS


def type_to_group(entity_type: str) -> str:
    for group, types in TREE_GROUPS.items():
        if entity_type in types:
            return group
    return "related"


def build_tree_graph(synthesized: dict) -> nx.DiGraph:
    if synthesized.get("hierarchy"):
        return build_explicit_tree_graph(synthesized["hierarchy"])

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


def build_explicit_tree_graph(hierarchy: list) -> nx.DiGraph:
    """Build a strict contextual tree from the synthesizer's hierarchy artifact."""
    G = nx.DiGraph()
    group_names = ("inputs", "outputs", "assumptions", "phenomena", "evidence")
    leaf_types = {
        "inputs": "Variable",
        "outputs": "PerformanceMetric",
        "assumptions": "Assumption",
        "phenomena": "Phenomenon",
        "evidence": "Evidence",
    }

    for paper in hierarchy:
        paper_id = paper["paper_id"]
        paper_node = f"paper::{paper_id}"
        G.add_node(paper_node, type="Paper", layer=0, label=paper.get("title") or paper_id)

        for section_index, section in enumerate(paper.get("sections", [])):
            section_id = section.get("id") or f"section_{section_index + 1}"
            section_node = f"{paper_node}::section::{section_id}"
            G.add_node(section_node, type="Section", layer=1, label=section.get("name") or section_id)
            G.add_edge(paper_node, section_node, relation="contains_section")

            page_nodes = {}
            for page in section.get("pages", []):
                page_node = f"{section_node}::page::{page}"
                page_nodes[page] = page_node
                G.add_node(page_node, type="Page", layer=2, label=f"Page {page}")
                G.add_edge(section_node, page_node, relation="contains_page")

            for equation_index, equation in enumerate(section.get("equations", [])):
                page = equation["page"]
                page_node = page_nodes.get(page)
                if page_node is None:
                    page_node = f"{section_node}::page::{page}"
                    G.add_node(page_node, type="Page", layer=2, label=f"Page {page}")
                    G.add_edge(section_node, page_node, relation="contains_page")
                    page_nodes[page] = page_node

                equation_id = equation.get("id") or f"equation_{equation_index + 1}"
                equation_label = equation.get("equation_name") or equation.get("name") or equation_id
                equation_node = f"{page_node}::equation::{equation_id}"
                equation_type = equation.get("type", "Equation")
                G.add_node(equation_node, type=equation_type, layer=3, label=equation_label)
                G.add_edge(page_node, equation_node, relation="contains_equation")

                for group_name in group_names:
                    values = equation.get(group_name, [])
                    if not values:
                        continue
                    group_node = f"{equation_node}::group::{group_name}"
                    G.add_node(group_node, type="TreeGroup", layer=4, label=group_name.title())
                    G.add_edge(equation_node, group_node, relation=f"has_{group_name}")
                    for value_index, value in enumerate(values):
                        leaf_node = f"{group_node}::leaf::{value_index + 1}"
                        G.add_node(leaf_node, type=leaf_types[group_name], layer=5, label=str(value))
                        G.add_edge(group_node, leaf_node, relation=f"contains_{group_name.rstrip('s')}")

    return G


def save_tree_graph(G: nx.DiGraph, output_dir=None):
    output_dir = output_dir or GRAPH_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    graphml_path = output_dir / "tree_agentic_mkg.graphml"
    nodes_path = output_dir / "tree_agentic_mkg_nodes.csv"
    edges_path = output_dir / "tree_agentic_mkg_edges.csv"

    nx.write_graphml(G, graphml_path)

    nodes = [{"node": n, **d} for n, d in G.nodes(data=True)]
    edges = [{"source": u, "target": v, **d} for u, v, d in G.edges(data=True)]

    pd.DataFrame(nodes).to_csv(nodes_path, index=False)
    pd.DataFrame(edges).to_csv(edges_path, index=False)

    print(f"Saved tree graph: {graphml_path}")
    print(f"Tree nodes: {G.number_of_nodes()}")
    print(f"Tree edges: {G.number_of_edges()}")


def build_and_save_tree_graph(synthesized: dict, output_dir=None):
    G = build_tree_graph(synthesized)
    save_tree_graph(G, output_dir=output_dir)
    return G
