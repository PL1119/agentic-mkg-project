import json
from html import escape
import pandas as pd
import networkx as nx

try:
    from .config import CODEX_GRAPH_DIR
except ImportError:
    from config import CODEX_GRAPH_DIR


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


def build_edge_title(data: dict) -> str:
    parts = [f"Relation: {data.get('relation', '')}"]
    if data.get("confidence"):
        parts.append(f"Confidence: {data['confidence']}")
    if data.get("evidence"):
        parts.append(f"Evidence: {data['evidence']}")
    return "<br>".join(parts)


def _detail_block(title: str, value) -> str:
    if value in (None, "", []):
        return ""
    if isinstance(value, list):
        items = "".join(f"<li>{escape(str(item))}</li>" for item in value)
        return f"<div class='detail-section'><h4>{escape(title)}</h4><ul>{items}</ul></div>"
    return f"<div class='detail-section'><h4>{escape(title)}</h4><div>{escape(str(value))}</div></div>"


def build_generic_detail_html(node_id: str, data: dict) -> str:
    return "".join(
        [
            "<div class='detail-card'>",
            f"<h2>{escape(str(data.get('label', node_id)))}</h2>",
            _detail_block("Internal ID", data.get("internal_id", node_id)),
            _detail_block("Type", data.get("type", "")),
            _detail_block("Description", data.get("description", "")),
            _detail_block("Papers", data.get("papers", "")),
            _detail_block("Pages", data.get("pages", "")),
            "</div>",
        ]
    )


def build_equation_detail_html(node_id: str, data: dict, detail: dict) -> str:
    latex = detail.get("latex") or detail.get("equation_text") or ""
    equation_block = ""
    if latex:
        equation_block = (
            "<div class='detail-section'><h4>Equation</h4>"
            f"<pre class='equation-block'>{escape(str(latex))}</pre></div>"
        )
    return "".join(
        [
            "<div class='detail-card equation-detail'>",
            f"<h2>{escape(str(detail.get('equation_name') or data.get('label', node_id)))}</h2>",
            _detail_block("Internal ID", detail.get("internal_id", node_id)),
            _detail_block("Type", detail.get("type", data.get("type", ""))),
            equation_block,
            _detail_block("Paper ID", detail.get("paper_id", "")),
            _detail_block("Page", detail.get("page", "")),
            _detail_block("Section", detail.get("section_name") or detail.get("section_id") or ""),
            _detail_block("Inputs", detail.get("inputs", [])),
            _detail_block("Outputs", detail.get("outputs", [])),
            _detail_block("Assumptions", detail.get("assumptions", [])),
            _detail_block("Phenomena", detail.get("phenomena", [])),
            _detail_block("Evidence", detail.get("evidence", [])),
            "</div>",
        ]
    )


def build_equation_detail_map(synthesized: dict) -> dict[str, dict]:
    details = {}
    for paper in synthesized.get("hierarchy", []):
        paper_id = paper.get("paper_id", "")
        for section in paper.get("sections", []):
            section_id = section.get("id", "")
            section_name = section.get("name", "")
            for equation in section.get("equations", []):
                equation_id = equation.get("id")
                if not equation_id:
                    continue
                details[equation_id] = {
                    "internal_id": equation_id,
                    "equation_name": equation.get("equation_name") or equation_id,
                    "type": equation.get("type", "Equation"),
                    "latex": equation.get("latex", ""),
                    "equation_text": equation.get("equation_text", ""),
                    "paper_id": paper_id,
                    "page": equation.get("page", ""),
                    "section_id": section_id,
                    "section_name": section_name,
                    "inputs": equation.get("inputs", []),
                    "outputs": equation.get("outputs", []),
                    "assumptions": equation.get("assumptions", []),
                    "phenomena": equation.get("phenomena", []),
                    "evidence": equation.get("evidence", []),
                }
    return details


def build_flat_graph(synthesized: dict) -> nx.MultiDiGraph:
    G = nx.MultiDiGraph()
    equation_details = build_equation_detail_map(synthesized)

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
        if entity["type"] in {"Equation", "Model"} and node_id in equation_details:
            node_data["detail_panel_html"] = build_equation_detail_html(node_id, node_data, equation_details[node_id])
            node_data["paper_id"] = equation_details[node_id].get("paper_id", "")
            node_data["page"] = equation_details[node_id].get("page", "")
            node_data["section_id"] = equation_details[node_id].get("section_id", "")
            node_data["section_name"] = equation_details[node_id].get("section_name", "")
            node_data["latex"] = equation_details[node_id].get("latex", "")
        else:
            node_data["detail_panel_html"] = build_generic_detail_html(node_id, node_data)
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
            node_data["detail_panel_html"] = build_generic_detail_html(triple["source"], node_data)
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
            node_data["detail_panel_html"] = build_generic_detail_html(triple["target"], node_data)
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
            confidence=triple.get("confidence", ""),
            paper_ids=";".join(map(str, triple.get("paper_ids", []))),
            pages=";".join(map(str, triple.get("pages", []))),
            title=build_edge_title(triple),
        )

    return G


def save_graph(G: nx.MultiDiGraph, name: str, output_dir=None):
    output_dir = output_dir or CODEX_GRAPH_DIR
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
