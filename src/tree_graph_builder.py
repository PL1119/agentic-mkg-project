import networkx as nx
import pandas as pd

try:
    from .config import CODEX_GRAPH_DIR
    from .ontology import TREE_GROUPS
    from .graph_builder import build_equation_detail_html, build_generic_detail_html
except ImportError:
    from config import CODEX_GRAPH_DIR
    from ontology import TREE_GROUPS
    from graph_builder import build_equation_detail_html, build_generic_detail_html


def build_tree_node_title(node_id: str, data: dict) -> str:
    parts = [
        f"Display Label: {data.get('label', node_id)}",
        f"Internal ID: {data.get('internal_id', node_id)}",
        f"Type: {data.get('type', 'Unknown')}",
        f"Level: {data.get('layer', '')}",
    ]
    if data.get("paper_id"):
        parts.append(f"Paper: {data['paper_id']}")
    if data.get("page"):
        parts.append(f"Page: {data['page']}")
    return "<br>".join(parts)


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
                G.add_node(
                    paper_node,
                    type="Paper",
                    layer=0,
                    label=paper_node,
                    display_label=paper_node,
                    internal_id=paper_node,
                    title=build_tree_node_title(paper_node, {"label": paper_node, "internal_id": paper_node, "type": "Paper", "layer": 0}),
                )
                paper_nodes[paper_node] = True

            page_node = f"{paper_node}_page_{pages[0]}"
            page_label = f"Page {pages[0]}"
            G.add_node(
                page_node,
                type="Page",
                layer=1,
                label=page_label,
                display_label=page_label,
                internal_id=page_node,
                page=pages[0],
                title=build_tree_node_title(page_node, {"label": page_label, "internal_id": page_node, "type": "Page", "layer": 1, "page": pages[0]}),
            )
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

            G.add_node(
                equation_node,
                type="Equation",
                layer=2,
                label=equation_node,
                display_label=equation_node,
                internal_id=equation_node,
                title=build_tree_node_title(equation_node, {"label": equation_node, "internal_id": equation_node, "type": "Equation", "layer": 2}),
            )
            G.add_edge(page_node, equation_node, relation="contains_equation")

            group = type_to_group(target_type)
            group_node = f"{equation_node}_{group}"

            G.add_node(
                group_node,
                type="TreeGroup",
                layer=3,
                label=group,
                display_label=group,
                internal_id=group_node,
                title=build_tree_node_title(group_node, {"label": group, "internal_id": group_node, "type": "TreeGroup", "layer": 3}),
            )
            G.add_edge(equation_node, group_node, relation=f"has_{group}")

            G.add_node(
                target,
                type=target_type,
                layer=4,
                label=target,
                display_label=target,
                internal_id=target,
                title=build_tree_node_title(target, {"label": target, "internal_id": target, "type": target_type, "layer": 4}),
            )
            G.add_edge(group_node, target, relation=triple["relation"])

            if source_type not in ["Equation", "Model"]:
                source_group = type_to_group(source_type)
                source_group_node = f"{equation_node}_{source_group}"

                G.add_node(
                    source_group_node,
                    type="TreeGroup",
                    layer=3,
                    label=source_group,
                    display_label=source_group,
                    internal_id=source_group_node,
                    title=build_tree_node_title(source_group_node, {"label": source_group, "internal_id": source_group_node, "type": "TreeGroup", "layer": 3}),
                )
                G.add_edge(equation_node, source_group_node, relation=f"has_{source_group}")

                G.add_node(
                    source,
                    type=source_type,
                    layer=4,
                    label=source,
                    display_label=source,
                    internal_id=source,
                    title=build_tree_node_title(source, {"label": source, "internal_id": source, "type": source_type, "layer": 4}),
                )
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
        paper_label = paper.get("title") or paper_id
        G.add_node(
            paper_node,
            type="Paper",
            layer=0,
            label=paper_label,
            display_label=paper_label,
            internal_id=paper_id,
            paper_id=paper_id,
            title=build_tree_node_title(paper_node, {"label": paper_label, "internal_id": paper_id, "type": "Paper", "layer": 0, "paper_id": paper_id}),
            detail_panel_html=build_generic_detail_html(paper_id, {"label": paper_label, "internal_id": paper_id, "type": "Paper", "papers": paper_id}),
        )

        for section_index, section in enumerate(paper.get("sections", [])):
            section_id = section.get("id") or f"section_{section_index + 1}"
            section_node = f"{paper_node}::section::{section_id}"
            section_label = section.get("name") or section_id
            G.add_node(
                section_node,
                type="Section",
                layer=1,
                label=section_label,
                display_label=section_label,
                internal_id=section_id,
                paper_id=paper_id,
                title=build_tree_node_title(section_node, {"label": section_label, "internal_id": section_id, "type": "Section", "layer": 1, "paper_id": paper_id}),
                detail_panel_html=build_generic_detail_html(section_id, {"label": section_label, "internal_id": section_id, "type": "Section", "papers": paper_id}),
            )
            G.add_edge(paper_node, section_node, relation="contains_section")

            page_nodes = {}
            for page in section.get("pages", []):
                page_node = f"{section_node}::page::{page}"
                page_nodes[page] = page_node
                page_label = f"Page {page}"
                G.add_node(
                    page_node,
                    type="Page",
                    layer=2,
                    label=page_label,
                    display_label=page_label,
                    internal_id=page_node,
                    paper_id=paper_id,
                    page=page,
                    title=build_tree_node_title(page_node, {"label": page_label, "internal_id": page_node, "type": "Page", "layer": 2, "paper_id": paper_id, "page": page}),
                    detail_panel_html=build_generic_detail_html(page_node, {"label": page_label, "internal_id": page_node, "type": "Page", "papers": paper_id, "pages": str(page)}),
                )
                G.add_edge(section_node, page_node, relation="contains_page")

            for equation_index, equation in enumerate(section.get("equations", [])):
                page = equation["page"]
                page_node = page_nodes.get(page)
                if page_node is None:
                    page_node = f"{section_node}::page::{page}"
                    page_label = f"Page {page}"
                    G.add_node(
                        page_node,
                        type="Page",
                        layer=2,
                        label=page_label,
                        display_label=page_label,
                        internal_id=page_node,
                        paper_id=paper_id,
                        page=page,
                        title=build_tree_node_title(page_node, {"label": page_label, "internal_id": page_node, "type": "Page", "layer": 2, "paper_id": paper_id, "page": page}),
                        detail_panel_html=build_generic_detail_html(page_node, {"label": page_label, "internal_id": page_node, "type": "Page", "papers": paper_id, "pages": str(page)}),
                    )
                    G.add_edge(section_node, page_node, relation="contains_page")
                    page_nodes[page] = page_node

                equation_id = equation.get("id") or f"equation_{equation_index + 1}"
                equation_label = equation.get("equation_name") or equation.get("name") or equation_id
                equation_node = f"{page_node}::equation::{equation_id}"
                equation_type = equation.get("type", "Equation")
                G.add_node(
                    equation_node,
                    type=equation_type,
                    layer=3,
                    label=equation_label,
                    display_label=equation_label,
                    internal_id=equation_id,
                    paper_id=paper_id,
                    page=page,
                    title=build_tree_node_title(equation_node, {"label": equation_label, "internal_id": equation_id, "type": equation_type, "layer": 3, "paper_id": paper_id, "page": page}),
                    latex=equation.get("latex", ""),
                    section_id=section_id,
                    section_name=section_label,
                    detail_panel_html=build_equation_detail_html(
                        equation_id,
                        {"label": equation_label, "type": equation_type},
                        {
                            "internal_id": equation_id,
                            "equation_name": equation_label,
                            "type": equation_type,
                            "latex": equation.get("latex", ""),
                            "equation_text": equation.get("equation_text", ""),
                            "paper_id": paper_id,
                            "page": page,
                            "section_id": section_id,
                            "section_name": section_label,
                            "inputs": equation.get("inputs", []),
                            "outputs": equation.get("outputs", []),
                            "assumptions": equation.get("assumptions", []),
                            "phenomena": equation.get("phenomena", []),
                            "evidence": equation.get("evidence", []),
                        },
                    ),
                )
                G.add_edge(page_node, equation_node, relation="contains_equation")

                for group_name in group_names:
                    values = equation.get(group_name, [])
                    if not values:
                        continue
                    group_node = f"{equation_node}::group::{group_name}"
                    group_label = group_name.title()
                    G.add_node(
                        group_node,
                        type="TreeGroup",
                        layer=4,
                        label=group_label,
                        display_label=group_label,
                        internal_id=group_node,
                        paper_id=paper_id,
                        page=page,
                        title=build_tree_node_title(group_node, {"label": group_label, "internal_id": group_node, "type": "TreeGroup", "layer": 4, "paper_id": paper_id, "page": page}),
                        detail_panel_html=build_generic_detail_html(group_node, {"label": group_label, "internal_id": group_node, "type": "TreeGroup", "papers": paper_id, "pages": str(page)}),
                    )
                    G.add_edge(equation_node, group_node, relation=f"has_{group_name}")
                    for value_index, value in enumerate(values):
                        leaf_node = f"{group_node}::leaf::{value_index + 1}"
                        leaf_label = str(value)
                        G.add_node(
                            leaf_node,
                            type=leaf_types[group_name],
                            layer=5,
                            label=leaf_label,
                            display_label=leaf_label,
                            internal_id=leaf_node,
                            paper_id=paper_id,
                            page=page,
                            title=build_tree_node_title(leaf_node, {"label": leaf_label, "internal_id": leaf_node, "type": leaf_types[group_name], "layer": 5, "paper_id": paper_id, "page": page}),
                            detail_panel_html=build_generic_detail_html(leaf_node, {"label": leaf_label, "internal_id": leaf_node, "type": leaf_types[group_name], "papers": paper_id, "pages": str(page)}),
                        )
                        G.add_edge(group_node, leaf_node, relation=f"contains_{group_name.rstrip('s')}")

    return G


def save_tree_graph(G: nx.DiGraph, output_dir=None):
    output_dir = output_dir or CODEX_GRAPH_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    graphml_path = output_dir / "tree_agentic_mkg.graphml"
    nodes_path = output_dir / "tree_agentic_mkg_nodes.csv"
    edges_path = output_dir / "tree_agentic_mkg_edges.csv"

    nx.write_graphml(G, graphml_path)

    nodes = [{"id": n, "node": n, "display_label": d.get("label", n), **d} for n, d in G.nodes(data=True)]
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
