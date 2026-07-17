"""Minimal Streamlit UI for local graph retrieval."""

from __future__ import annotations

import base64
from pathlib import Path
import sys

try:
    import streamlit as st
except ImportError:  # pragma: no cover - allows helper tests without Streamlit installed
    st = None

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.grounded_answer import generate_and_write_grounded_answer
from src.graph_retrieval import (
    RETRIEVAL_DIR,
    resolve_output_paths,
    retrieve_graph_matches,
    write_retrieval_outputs,
)


APP_TITLE = "Graph Retrieval Explorer"
APP_DESCRIPTION = (
    "A local interface for searching the synthesized flat MKG with TF-IDF and "
    "expanding the top matches by one graph hop."
)


def render_result_summary(match: dict) -> str:
    score = match.get("score")
    score_text = f"{score:.4f}" if isinstance(score, (int, float)) else "n/a"
    parts = [
        f"**{match.get('rank', '?')}. {match.get('display_label', match.get('node_id', 'Node'))}**",
        f"Score: `{score_text}`",
        f"ID: `{match.get('node_id', '')}`",
        f"Type: `{match.get('node_type', '')}`",
        f"Paper: `{match.get('paper_id', '')}`",
        f"Page: `{match.get('page', '')}`",
        f"Section: `{match.get('section_name', '')}`",
    ]
    return " | ".join(parts)


def _render_field_list(title: str, values: list[str]) -> None:
    if not values:
        return
    with st.expander(title, expanded=False):
        for value in values:
            st.write(f"- {value}")


def _render_match(match: dict) -> None:
    st.markdown(render_result_summary(match))
    with st.expander("Details", expanded=False):
        if match.get("equation"):
            st.code(match["equation"], language="latex")
        st.write(f"Internal ID: `{match.get('internal_id', '')}`")
        st.write(f"Node name: `{match.get('node_name', '')}`")
        st.write(f"Paper ID: `{match.get('paper_id', '')}`")
        st.write(f"Page: `{match.get('page', '')}`")
        st.write(f"Section: `{match.get('section_name', '')}`")
        _render_field_list("Inputs", match.get("inputs", []))
        _render_field_list("Outputs", match.get("outputs", []))
        _render_field_list("Assumptions", match.get("assumptions", []))
        _render_field_list("Phenomena", match.get("phenomena", []))
        _render_field_list("Evidence", match.get("evidence", []))
        if match.get("neighbors"):
            with st.expander("One-hop neighbors", expanded=False):
                for neighbor in match["neighbors"]:
                    st.write(f"- {neighbor.get('display_label', neighbor.get('node_id', 'Node'))} ({neighbor.get('relation', '')})")
        if match.get("edges"):
            with st.expander("Connecting edges", expanded=False):
                for edge in match["edges"]:
                    st.write(
                        f"- {edge.get('source', '')} -> {edge.get('target', '')} "
                        f"({edge.get('relation', '')})"
                    )


def _format_confidence(confidence: float) -> str:
    return f"{confidence:.4f}" if isinstance(confidence, (int, float)) else "n/a"


def _equation_text_for_display(equation: object) -> str:
    if equation is None:
        return ""
    return str(equation)


def _render_equation_for_grounded_answer(equation: object) -> None:
    equation_text = _equation_text_for_display(equation)
    if not equation_text:
        return
    st.code(equation_text, language=None)


def _html_file_to_data_uri(html_path: Path) -> str:
    encoded = base64.b64encode(html_path.read_bytes()).decode("ascii")
    return f"data:text/html;base64,{encoded}"


def _render_grounded_answer(answer: dict, answer_path: Path) -> None:
    st.subheader("Grounded Scientific Answer")
    st.caption(f"Answer artifact: `{answer_path}`")
    status = answer.get("answer_status", "grounded")
    if status == "insufficient_evidence":
        st.warning(answer.get("direct_answer", "Insufficient evidence."))
    else:
        st.markdown(answer.get("direct_answer", ""))

    st.write(f"Retrieval-support confidence: `{_format_confidence(answer.get('confidence'))}`")

    with st.expander("Equations / Models", expanded=True):
        equations = answer.get("relevant_equations", [])
        if not equations:
            st.write("No retrieved equations or models were grounded for this answer.")
        for equation in equations:
            st.markdown(f"**{equation.get('name', '')}**")
            st.write(f"Node ID: `{equation.get('node_id', '')}`")
            st.write(
                f"Paper: `{equation.get('paper_id', '')}` | "
                f"Page: `{equation.get('page', '')}` | "
                f"Section: `{equation.get('section', '')}`"
            )
            if equation.get("equation"):
                _render_equation_for_grounded_answer(equation["equation"])
            if equation.get("explanation"):
                st.write(equation["explanation"])
            _render_field_list("Inputs", equation.get("inputs", []))
            _render_field_list("Outputs", equation.get("outputs", []))
            _render_field_list("Assumptions", equation.get("assumptions", []))
            _render_field_list("Phenomena", equation.get("phenomena", []))
            _render_field_list("Evidence", equation.get("evidence", []))

    with st.expander("Variables", expanded=False):
        variables = answer.get("variables", [])
        if not variables:
            st.write("No retrieved variables were cited.")
        for variable in variables:
            st.write(
                f"- `{variable.get('node_id', '')}` | {variable.get('name', '')} | "
                f"role: `{variable.get('role', '')}` | type: `{variable.get('node_type', '')}` | "
                f"Paper: `{variable.get('paper_id', '')}` | Page: `{variable.get('page', '')}` | "
                f"Section: `{variable.get('section', '')}`"
            )
            if variable.get("description"):
                st.write(f"  {variable.get('description')}")

    with st.expander("Relationships", expanded=False):
        facts = answer.get("supporting_graph_facts", [])
        if not facts:
            st.write("No supporting retrieved graph facts were cited.")
        for fact in facts:
            st.write(
                f"- `{fact.get('source', '')}` -> `{fact.get('target', '')}` "
                f"via `{fact.get('relation', '')}`"
            )
            if fact.get("evidence"):
                st.write(f"  Evidence: {fact.get('evidence')}")

    with st.expander("Evidence", expanded=False):
        evidence_items = answer.get("evidence", [])
        if not evidence_items:
            st.write("No evidence items were cited.")
        for item in evidence_items:
            if item.get("kind") == "node":
                st.write(
                    f"- Node `{item.get('node_id', '')}` | "
                    f"Paper: `{item.get('paper_id', '')}` | Page: `{item.get('page', '')}` | "
                    f"Section: `{item.get('section', '')}`"
                )
            else:
                st.write(
                    f"- Edge `{item.get('source', '')}` -> `{item.get('target', '')}` "
                    f"via `{item.get('relation', '')}`"
                )
            st.write(f"  {item.get('text', '')}")

    with st.expander("Provenance", expanded=False):
        provenance = answer.get("provenance", [])
        if not provenance:
            st.write("No provenance records were cited.")
        for record in provenance:
            st.write(
                f"- `{record.get('node_id', '')}` | Paper: `{record.get('paper_id', '')}` | "
                f"Page: `{record.get('page', '')}` | Section: `{record.get('section', '')}`"
            )

    with st.expander("Limitations", expanded=False):
        for limitation in answer.get("limitations", []):
            st.write(f"- {limitation}")


def run_search(query: str, top_k: int) -> tuple[dict, dict, Path, Path | None, Path]:
    result = retrieve_graph_matches(query, top_k=top_k)
    answer, answer_path = generate_and_write_grounded_answer(result)
    json_path, html_path = resolve_output_paths(query, top_k, html=True)
    write_retrieval_outputs(result, json_path, html_path=html_path)
    return result, answer, json_path, html_path, answer_path


def main() -> None:
    if st is None:
        raise RuntimeError(
            "Streamlit is not installed. Install requirements.txt and run the app again."
        )
    st.set_page_config(page_title=APP_TITLE, layout="wide")
    st.title(APP_TITLE)
    st.write(APP_DESCRIPTION)
    st.caption(f"Retrieval outputs are written under `{RETRIEVAL_DIR}`.")

    query = st.text_input("Query", placeholder="How is recoil pressure modeled?")
    top_k = st.slider("Top-k", min_value=1, max_value=10, value=5, step=1)
    search_clicked = st.button("Search", type="primary")

    if search_clicked:
        if not query.strip():
            st.error("Please enter a query before searching.")
            return
        with st.spinner("Searching graph..."):
            result, answer, json_path, html_path, answer_path = run_search(query, top_k)
            html_src = _html_file_to_data_uri(html_path) if html_path is not None else None

        st.subheader("Saved outputs")
        st.code(str(json_path), language="text")
        if html_path is not None:
            st.code(str(html_path), language="text")
            html_text = html_path.read_text(encoding="utf-8")
            st.download_button(
                label="Download HTML subgraph",
                data=html_text,
                file_name=html_path.name,
                mime="text/html",
            )

        _render_grounded_answer(answer, answer_path)

        st.subheader("Ranked Matches")
        if not result["matches"]:
            st.info("No matches returned for this query.")
        for match in result["matches"]:
            _render_match(match)

        st.subheader("Interactive Retrieved Subgraph")
        if html_src is not None:
            st.iframe(html_src, width="stretch", height=750)

        st.subheader("Retrieved Subgraph")
        st.write(f"Nodes: {len(result.get('subgraph', {}).get('nodes', []))}")
        st.write(f"Edges: {len(result.get('subgraph', {}).get('edges', []))}")
        with st.expander("Raw JSON", expanded=False):
            st.json(result)


if __name__ == "__main__":
    main()
