"""Deterministic graph retrieval over the synthesized flat MKG."""

from __future__ import annotations

import argparse
import json
import math
import re
from pathlib import Path
from typing import Any

import networkx as nx
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

try:
    from .config import CODEX_SYNTHESIZED_DIR, OUTPUTS_DIR
    from .visualization import draw_interactive
except ImportError:  # pragma: no cover - fallback for direct execution
    from config import CODEX_SYNTHESIZED_DIR, OUTPUTS_DIR
    from visualization import draw_interactive


RETRIEVAL_DIR = OUTPUTS_DIR / "retrieval"
DEFAULT_GRAPH_DIR = CODEX_SYNTHESIZED_DIR / "graphs"
DEFAULT_SYNTHESIZED_PATH = CODEX_SYNTHESIZED_DIR / "synthesized_mkg.json"
DEFAULT_NODES_PATH = DEFAULT_GRAPH_DIR / "flat_agentic_mkg_nodes.csv"
DEFAULT_EDGES_PATH = DEFAULT_GRAPH_DIR / "flat_agentic_mkg_edges.csv"


def _clean_scalar(value: Any) -> Any:
    if value is None:
        return ""
    if isinstance(value, (list, tuple, set)):
        return [_clean_scalar(item) for item in value]
    if isinstance(value, float) and math.isnan(value):
        return ""
    if isinstance(value, (pd.Series, pd.Index)):
        return [str(item) for item in value.tolist()]
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if float(value).is_integer():
            return int(value)
        return float(value)
    text = str(value).strip()
    if text.lower() == "nan":
        return ""
    return text


def _parse_semicolon_list(value: Any) -> list[Any]:
    cleaned = _clean_scalar(value)
    if cleaned in ("", [], None):
        return []
    if isinstance(cleaned, list):
        return cleaned
    if not isinstance(cleaned, str):
        return [cleaned]
    parts = [part.strip() for part in cleaned.split(";") if part.strip()]
    parsed: list[Any] = []
    for part in parts:
        if part.isdigit():
            parsed.append(int(part))
        else:
            parsed.append(part)
    return parsed


def _join_values(*values: Any) -> str:
    parts: list[str] = []
    for value in values:
        if value in ("", None, [], ()):
            continue
        if isinstance(value, list):
            parts.extend(str(item) for item in value if str(item).strip())
            continue
        if isinstance(value, str) and ";" in value:
            parts.extend(part.strip() for part in value.split(";") if part.strip())
            continue
        parts.append(str(value))
    return " ".join(parts)


def _paper_page_section_from_node(data: dict[str, Any], details: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    details = details or {}
    node_id = str(data.get("internal_id") or data.get("id") or data.get("node") or "")
    detail = details.get(node_id, {})

    paper_id = _clean_scalar(data.get("paper_id") or detail.get("paper_id") or "")
    page = _clean_scalar(data.get("page") or detail.get("page") or "")
    section_id = _clean_scalar(data.get("section_id") or detail.get("section_id") or "")
    section_name = _clean_scalar(data.get("section_name") or detail.get("section_name") or "")

    paper_ids = _parse_semicolon_list(data.get("paper_ids") or data.get("papers") or detail.get("paper_ids") or detail.get("papers"))
    pages = _parse_semicolon_list(data.get("pages") or detail.get("pages"))

    if not paper_id and paper_ids:
        paper_id = _clean_scalar(paper_ids[0])
    if not page and pages:
        page = _clean_scalar(pages[0])
    if not section_name and section_id:
        section_name = section_id

    return {
        "paper_id": paper_id,
        "paper_ids": paper_ids,
        "page": page,
        "pages": pages,
        "section_id": section_id,
        "section_name": section_name,
    }


def load_synthesized_graph_data(
    graph_dir: Path | None = None,
    synthesized_path: Path | None = None,
) -> tuple[nx.MultiDiGraph, dict[str, dict[str, Any]]]:
    graph_dir = graph_dir or DEFAULT_GRAPH_DIR
    synthesized_path = synthesized_path or DEFAULT_SYNTHESIZED_PATH

    nodes_path = graph_dir / "flat_agentic_mkg_nodes.csv"
    edges_path = graph_dir / "flat_agentic_mkg_edges.csv"

    nodes_df = pd.read_csv(nodes_path)
    edges_df = pd.read_csv(edges_path)

    graph = nx.MultiDiGraph()
    for _, row in nodes_df.iterrows():
        node_id = _clean_scalar(row.get("id") or row.get("node") or row.get("internal_id"))
        if not node_id:
            continue
        attrs = {column: _clean_scalar(row[column]) for column in nodes_df.columns}
        attrs["paper_ids"] = _parse_semicolon_list(attrs.get("paper_ids") or attrs.get("papers"))
        attrs["pages"] = _parse_semicolon_list(attrs.get("pages"))
        graph.add_node(node_id, **attrs)

    for _, row in edges_df.iterrows():
        source = _clean_scalar(row.get("source"))
        target = _clean_scalar(row.get("target"))
        if not source or not target:
            continue
        attrs = {column: _clean_scalar(row[column]) for column in edges_df.columns if column not in {"source", "target"}}
        attrs["paper_ids"] = _parse_semicolon_list(attrs.get("paper_ids"))
        attrs["pages"] = _parse_semicolon_list(attrs.get("pages"))
        graph.add_edge(source, target, **attrs)

    details = load_equation_details(synthesized_path)
    return graph, details


def load_equation_details(synthesized_path: Path | None = None) -> dict[str, dict[str, Any]]:
    synthesized_path = synthesized_path or DEFAULT_SYNTHESIZED_PATH
    if not synthesized_path.exists():
        return {}

    synthesized = json.loads(synthesized_path.read_text(encoding="utf-8"))
    details: dict[str, dict[str, Any]] = {}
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


def build_search_text(node_id: str, data: dict[str, Any], detail: dict[str, Any] | None = None) -> str:
    detail = detail or {}
    provenance = _paper_page_section_from_node(data, {node_id: detail} if detail else {})
    node_type = str(detail.get("type") or data.get("type", "")).strip()
    model_boost = ""
    if node_type in {"Equation", "Model"}:
        model_boost = " model modeled modeling equation formula law computes describes predicts "
    labels = [
        data.get("display_label", ""),
        data.get("label", ""),
        data.get("node_name", ""),
        detail.get("equation_name", ""),
        data.get("type", ""),
        detail.get("type", ""),
        data.get("description", ""),
        detail.get("latex", ""),
        detail.get("equation_text", ""),
        provenance["paper_id"],
        provenance["page"],
        provenance["section_id"],
        provenance["section_name"],
        data.get("title", ""),
        _join_values(data.get("papers", ""), data.get("pages", "")),
        _join_values(provenance["paper_ids"], provenance["pages"]),
        _join_values(detail.get("inputs", [])),
        _join_values(detail.get("outputs", [])),
        _join_values(detail.get("assumptions", [])),
        _join_values(detail.get("phenomena", [])),
        _join_values(detail.get("evidence", [])),
        model_boost,
    ]
    return " ".join(part for part in map(str, labels) if part and str(part).strip())


def build_node_output(
    node_id: str,
    data: dict[str, Any],
    detail: dict[str, Any] | None = None,
    score: float | None = None,
) -> dict[str, Any]:
    detail = detail or {}
    provenance = _paper_page_section_from_node(data, {node_id: detail} if detail else {})
    node_type = detail.get("type") or data.get("type", "")
    display_label = detail.get("equation_name") or data.get("display_label") or data.get("label") or node_id
    node_output = {
        "node_id": node_id,
        "internal_id": _clean_scalar(data.get("internal_id") or node_id),
        "display_label": _clean_scalar(display_label),
        "node_type": _clean_scalar(node_type),
        "node_name": _clean_scalar(data.get("node_name") or data.get("label") or display_label),
        "description": _clean_scalar(data.get("description") or ""),
        "paper_id": provenance["paper_id"],
        "paper_ids": provenance["paper_ids"],
        "page": provenance["page"],
        "pages": provenance["pages"],
        "section_id": provenance["section_id"],
        "section_name": provenance["section_name"],
        "equation": _clean_scalar(detail.get("latex") or detail.get("equation_text") or data.get("latex") or ""),
        "inputs": [str(item) for item in detail.get("inputs", [])],
        "outputs": [str(item) for item in detail.get("outputs", [])],
        "assumptions": [str(item) for item in detail.get("assumptions", [])],
        "phenomena": [str(item) for item in detail.get("phenomena", [])],
        "evidence": [str(item) for item in detail.get("evidence", [])],
    }
    if score is not None:
        node_output["score"] = float(score)
    return node_output


def _incident_edges(graph: nx.MultiDiGraph, node_id: str) -> list[dict[str, Any]]:
    edges: list[dict[str, Any]] = []
    for source, target, key, data in graph.in_edges(node_id, keys=True, data=True):
        edges.append({"source": source, "target": target, "key": key, **data})
    for source, target, key, data in graph.out_edges(node_id, keys=True, data=True):
        edges.append({"source": source, "target": target, "key": key, **data})
    return edges


def _dedupe_edge_records(edges: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[tuple[Any, ...]] = set()
    deduped: list[dict[str, Any]] = []
    for edge in edges:
        signature = (
            edge.get("source"),
            edge.get("target"),
            edge.get("relation"),
            edge.get("evidence"),
            edge.get("confidence"),
            tuple(edge.get("paper_ids", []) if isinstance(edge.get("paper_ids"), list) else _parse_semicolon_list(edge.get("paper_ids"))),
            tuple(edge.get("pages", []) if isinstance(edge.get("pages"), list) else _parse_semicolon_list(edge.get("pages"))),
        )
        if signature in seen:
            continue
        seen.add(signature)
        deduped.append(edge)
    return deduped


def _build_subgraph(graph: nx.MultiDiGraph, node_ids: list[str]) -> tuple[nx.MultiDiGraph, list[dict[str, Any]]]:
    selected = set(node_ids)
    edges: list[dict[str, Any]] = []
    for node_id in node_ids:
        for edge in _incident_edges(graph, node_id):
            source = edge["source"]
            target = edge["target"]
            if source in selected or target in selected:
                edges.append(edge)
                selected.add(source)
                selected.add(target)

    subgraph = nx.MultiDiGraph()
    for node_id in selected:
        if node_id in graph:
            subgraph.add_node(node_id, **graph.nodes[node_id])
    for edge in _dedupe_edge_records(edges):
        attrs = {k: v for k, v in edge.items() if k not in {"source", "target", "key"}}
        subgraph.add_edge(edge["source"], edge["target"], **attrs)
    return subgraph, _dedupe_edge_records(edges)


def retrieve_graph_matches(
    query: str,
    top_k: int = 5,
    graph_dir: Path | None = None,
    synthesized_path: Path | None = None,
) -> dict[str, Any]:
    if query is None or not str(query).strip():
        raise ValueError("Query must not be empty.")
    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    graph, details = load_synthesized_graph_data(graph_dir=graph_dir, synthesized_path=synthesized_path)
    node_ids = list(graph.nodes())
    if not node_ids:
        return {"query": query, "top_k": top_k, "matches": [], "subgraph": {"nodes": [], "edges": []}}

    records = [build_search_text(node_id, graph.nodes[node_id], details.get(node_id, {})) for node_id in node_ids]
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(records)
    query_vector = vectorizer.transform([query])
    similarities = cosine_similarity(query_vector, matrix).ravel()

    query_lower = query.lower()
    model_intent = any(
        token in query_lower
        for token in ("model", "modeled", "modeling", "equation", "formula", "law", "predict", "describ")
    )
    if model_intent:
        for index, node_id in enumerate(node_ids):
            node_type = str(details.get(node_id, {}).get("type") or graph.nodes[node_id].get("type", "")).strip()
            if node_type in {"Equation", "Model"}:
                similarities[index] *= 1.35
            else:
                similarities[index] *= 0.9

    ranked_indices = [index for index in similarities.argsort()[::-1] if similarities[index] > 0]
    ranked_indices = ranked_indices[:top_k]

    matches: list[dict[str, Any]] = []
    subgraph_node_ids: list[str] = []
    subgraph_edge_records: list[dict[str, Any]] = []

    for rank, index in enumerate(ranked_indices, start=1):
        node_id = node_ids[index]
        data = graph.nodes[node_id]
        detail = details.get(node_id, {})
        score = float(similarities[index])
        match = build_node_output(node_id, data, detail, score=score)
        match["rank"] = rank

        neighbor_ids: set[str] = set()
        neighbor_records: list[dict[str, Any]] = []
        edge_records: list[dict[str, Any]] = []

        for edge_data in _incident_edges(graph, node_id):
            source = edge_data["source"]
            target = edge_data["target"]
            neighbor_id = target if source == node_id else source
            if neighbor_id not in graph:
                continue
            neighbor_ids.add(neighbor_id)
            edge_record = {
                "source": source,
                "target": target,
                "relation": edge_data.get("relation", ""),
                "evidence": edge_data.get("evidence", ""),
                "confidence": edge_data.get("confidence", ""),
                "paper_ids": _parse_semicolon_list(edge_data.get("paper_ids")),
                "pages": _parse_semicolon_list(edge_data.get("pages")),
            }
            edge_records.append(edge_record)

        for neighbor_id in sorted(neighbor_ids):
            neighbor_data = graph.nodes[neighbor_id]
            neighbor_detail = details.get(neighbor_id, {})
            neighbor_records.append(build_node_output(neighbor_id, neighbor_data, neighbor_detail))

        match["neighbors"] = neighbor_records
        match["edges"] = _dedupe_edge_records(edge_records)
        matches.append(match)
        subgraph_node_ids.extend([node_id, *sorted(neighbor_ids)])
        subgraph_edge_records.extend(edge_records)

    subgraph, _ = _build_subgraph(graph, subgraph_node_ids)
    subgraph_nodes = []
    for node_id, data in subgraph.nodes(data=True):
        subgraph_nodes.append(build_node_output(node_id, data, details.get(node_id, {})))

    result = {
        "query": query,
        "top_k": top_k,
        "retrieval_method": "tfidf_cosine",
        "matches": matches,
        "subgraph": {
            "nodes": sorted(subgraph_nodes, key=lambda item: item["node_id"]),
            "edges": _dedupe_edge_records(subgraph_edge_records),
        },
    }
    return result


def _slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "_", text)
    text = re.sub(r"_+", "_", text).strip("_")
    return text or "query"


def resolve_output_paths(
    query: str,
    top_k: int,
    output_path: str | Path | None = None,
    html: bool = False,
) -> tuple[Path, Path | None]:
    if output_path is None:
        RETRIEVAL_DIR.mkdir(parents=True, exist_ok=True)
        stem = f"{_slugify(query)}_top{top_k}"
        json_path = RETRIEVAL_DIR / f"{stem}.json"
        html_path = RETRIEVAL_DIR / f"{stem}.html" if html else None
        return json_path, html_path

    path = Path(output_path)
    if path.suffix.lower() == ".json":
        path.parent.mkdir(parents=True, exist_ok=True)
        html_path = path.with_suffix(".html") if html else None
        return path, html_path

    if path.exists() and path.is_file():
        path.parent.mkdir(parents=True, exist_ok=True)
        html_path = path.with_suffix(".html") if html else None
        return path, html_path

    path.mkdir(parents=True, exist_ok=True)
    stem = f"{_slugify(query)}_top{top_k}"
    json_path = path / f"{stem}.json"
    html_path = path / f"{stem}.html" if html else None
    return json_path, html_path


def write_retrieval_outputs(
    result: dict[str, Any],
    json_path: Path,
    html_path: Path | None = None,
    graph_dir: Path | None = None,
    synthesized_path: Path | None = None,
) -> None:
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")

    if html_path is None:
        return

    graph, details = load_synthesized_graph_data(graph_dir=graph_dir, synthesized_path=synthesized_path)
    subgraph = nx.MultiDiGraph()
    node_ids = [node["node_id"] for node in result.get("subgraph", {}).get("nodes", [])]
    for node_id in node_ids:
        if node_id in graph:
            subgraph.add_node(node_id, **graph.nodes[node_id])
    for edge in result.get("subgraph", {}).get("edges", []):
        source = edge.get("source")
        target = edge.get("target")
        if source in subgraph and target in subgraph:
            attrs = {k: v for k, v in edge.items() if k not in {"source", "target"}}
            subgraph.add_edge(source, target, **attrs)

    html_path.parent.mkdir(parents=True, exist_ok=True)
    draw_interactive(subgraph, html_path.stem, tree=False, output_dir=html_path.parent)


def run_cli(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", required=True, help="Natural-language query or keywords.")
    parser.add_argument("--top-k", type=int, default=5, help="Maximum number of matches to return.")
    parser.add_argument("--output", dest="output_path", default=None, help="Optional output JSON file or directory.")
    parser.add_argument("--html", action="store_true", help="Write an interactive HTML subgraph.")
    parser.add_argument("--graph-dir", default=None, help="Override the flat graph directory.")
    parser.add_argument("--synthesized", default=None, help="Override the synthesized_mkg.json path.")
    args = parser.parse_args(argv)

    graph_dir = Path(args.graph_dir) if args.graph_dir else None
    synthesized_path = Path(args.synthesized) if args.synthesized else None
    result = retrieve_graph_matches(args.query, top_k=args.top_k, graph_dir=graph_dir, synthesized_path=synthesized_path)
    json_path, html_path = resolve_output_paths(args.query, args.top_k, output_path=args.output_path, html=args.html)
    write_retrieval_outputs(result, json_path, html_path=html_path, graph_dir=graph_dir, synthesized_path=synthesized_path)
    result["output_json"] = str(json_path)
    if html_path is not None:
        result["output_html"] = str(html_path)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"Saved retrieval JSON: {json_path}")
    if html_path is not None:
        print(f"Saved retrieval HTML: {html_path}")
    return 0


def main() -> None:
    raise SystemExit(run_cli())


if __name__ == "__main__":
    main()
