"""Dual-path Streamlit UI for legacy and governed engineering retrieval."""

from __future__ import annotations

import base64
import json
from pathlib import Path
import sys

try:
    import streamlit as st
except ImportError:  # pragma: no cover - allows helper tests without Streamlit installed
    st = None

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.streamlit_components import (
    DEFAULT_GOVERNED_FORM_STATE,
    GOVERNED_TASK_TYPES,
    HUMAN_REVIEW_WORKBENCH_MODE,
    MODE_DESCRIPTIONS,
    MODE_LABELS,
    answer_status_metadata,
    build_answer_sections,
    build_comparison_rows,
    build_evidence_rows,
    build_missing_information_rows,
)
from app.streamlit_components.pending_candidate_view import (
    build_pending_candidate_card,
    build_pending_candidate_summary,
)
from app.streamlit_components.workflow_trace_view import build_workflow_trace_rows
from app.streamlit_engineering import (
    GovernedQueryExecutionError,
    describe_governed_graph_status,
    ensure_phase3_session_state,
    execute_governed_query,
)
from app.streamlit_review_workbench import default_review_workbench_state, render_review_workbench
from src.grounded_answer import generate_and_write_grounded_answer
from src.graph_retrieval import (
    RETRIEVAL_DIR,
    resolve_output_paths,
    retrieve_graph_matches,
    write_retrieval_outputs,
)


APP_TITLE = "Graph Retrieval Explorer"
APP_DESCRIPTION = (
    "A local interface for the legacy flat MKG search path and the governed "
    "engineering retrieval-and-answer path."
)

LEGACY_MKG_MODE = "LEGACY_MKG"
GOVERNED_ENGINEERING_MODE = "GOVERNED_ENGINEERING"
REVIEW_WORKBENCH_MODE = HUMAN_REVIEW_WORKBENCH_MODE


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


def _render_saved_paths(paths: list[str]) -> None:
    if not paths:
        return
    st.caption("Saved artifacts")
    for path in paths:
        st.code(path, language="text")


def _render_legacy_view(state: dict) -> None:
    query = st.text_input("Query", key="legacy_query_input", placeholder="How is recoil pressure modeled?")
    top_k = st.slider("Top-k", min_value=1, max_value=10, value=5, step=1, key="legacy_top_k_input")
    search_clicked = st.button("Search Legacy MKG", type="primary")

    if search_clicked:
        if not query.strip():
            st.error("Please enter a query before searching.")
        else:
            with st.spinner("Searching legacy graph..."):
                result, answer, json_path, html_path, answer_path = run_search(query, top_k)
            state["latest_query"] = query
            state["latest_retrieval_result"] = result
            state["latest_answer"] = answer
            state["artifact_paths"] = {
                "retrieval_json": str(json_path),
                "retrieval_html": str(html_path) if html_path is not None else "",
                "answer_json": str(answer_path),
            }
            state["selected_model"] = None
            state["error"] = None

    result = state.get("latest_retrieval_result")
    answer = state.get("latest_answer")
    if not result or not answer:
        return

    st.subheader("Saved outputs")
    _render_saved_paths([path for path in state.get("artifact_paths", {}).values() if path])
    html_path_value = state.get("artifact_paths", {}).get("retrieval_html")
    if html_path_value:
        html_path = Path(html_path_value)
        if html_path.exists():
            html_text = html_path.read_text(encoding="utf-8")
            st.download_button(
                label="Download HTML subgraph",
                data=html_text,
                file_name=html_path.name,
                mime="text/html",
            )

    _render_grounded_answer(answer, Path(state["artifact_paths"]["answer_json"]))

    st.subheader("Ranked Matches")
    if not result["matches"]:
        st.info("No matches returned for this query.")
    for match in result["matches"]:
        _render_match(match)

    st.subheader("Interactive Retrieved Subgraph")
    if html_path_value and Path(html_path_value).exists():
        st.iframe(_html_file_to_data_uri(Path(html_path_value)), width="stretch", height=750)

    st.subheader("Retrieved Subgraph")
    st.write(f"Nodes: {len(result.get('subgraph', {}).get('nodes', []))}")
    st.write(f"Edges: {len(result.get('subgraph', {}).get('edges', []))}")
    with st.expander("Raw JSON", expanded=False):
        st.json(result)


def _render_status_panel(execution: dict) -> None:
    answer = execution["answer"]
    graph_status = execution["graph_status"]
    status_meta = answer_status_metadata(answer.get("outcome", ""))
    message = status_meta["description"]
    if answer.get("outcome") == "NO_APPROVED_KNOWLEDGE":
        message = "No Controller-approved engineering models are currently available."
    panel = getattr(st, status_meta["tone"], st.info)
    panel(message)
    st.caption(
        f"Governed graph version: `{graph_status.get('graph_version') or 'none'}` | "
        f"Accepted models: `{graph_status.get('accepted_model_count', 0)}` | "
        f"Pending items: `{graph_status.get('pending_count', 0)}` | "
        f"Pending human review: `{graph_status.get('pending_review_count', 0)}` | "
        f"Approved decisions: `{graph_status.get('approved_review_count', 0)}` | "
        f"Rejected decisions: `{graph_status.get('rejected_review_count', 0)}` | "
        f"Revision requested: `{graph_status.get('revision_requested_review_count', 0)}`"
    )
    if answer.get("outcome") == "NO_APPROVED_KNOWLEDGE":
        with st.expander("Why the governed assistant abstained", expanded=False):
            st.write("Held or pending engineering records are not used as approved answers.")
            st.write("The governed assistant does not silently fall back to the legacy MKG path.")


def _render_simple_list(items) -> None:
    for item in items:
        if isinstance(item, dict):
            label = item.get("label") or item.get("name") or item.get("description") or json.dumps(item, ensure_ascii=False)
            st.write(f"- {label}")
        else:
            st.write(f"- {item}")


def _render_answer_sections(answer: dict) -> None:
    for section in build_answer_sections(answer):
        title = section["title"]
        value = section["value"]
        if title == "Answer summary":
            st.subheader(title)
            st.write(value)
        elif title == "Recommended model":
            st.subheader(title)
            st.write((value or {}).get("candidate_name", "No recommended governed model."))
            rationale = (value or {}).get("selection_rationale", [])
            if rationale:
                st.caption("Selection rationale: " + "; ".join(rationale))
        elif title == "Equation":
            st.subheader(title)
            st.code(str(value), language=None)
        elif title == "Applicability":
            st.subheader(title)
            st.write((value or {}).get("overall_applicability", "insufficient_information"))
            for warning in (value or {}).get("warnings", []):
                st.write(f"- Warning: {warning}")
            for item in (value or {}).get("disqualifying_conditions", []):
                st.write(f"- Disqualifying condition: {item}")
        elif title == "Missing information":
            st.subheader(title)
            rows = build_missing_information_rows(answer)
            for row in rows:
                st.write(f"- {row['name']}: {row['reason_required']}")
                st.write(f"  Blocks use: {'yes' if row['blocks_use'] else 'no'}")
                st.write(f"  User can provide: {'yes' if row['user_can_provide'] else 'no'}")
                if row["follow_up_question"]:
                    st.code(row["follow_up_question"], language="text")
        elif title == "Implementation guidance":
            st.subheader(title)
            st.caption("Non-executable implementation guidance")
            for step in (value or {}).get("ordered_steps", []):
                st.write(f"- Step {step.get('order')}: {step.get('instruction')}")
        elif title == "Evidence and provenance":
            st.subheader(title)
            with st.expander("Evidence and provenance details", expanded=False):
                for row in build_evidence_rows(answer):
                    st.write(
                        f"- {row['paper']} p.{row['page']} {row['section']} "
                        f"{row['chunk']}: {row['evidence_text']}"
                    )
                    with st.expander("Advanced source details", expanded=False):
                        st.write(f"Evidence ID: `{row['evidence_id']}`")
                        st.write(f"Graph node IDs: `{row['graph_node_ids']}`")
                        st.write(f"Verification: `{row['verification_status']}`")
                        st.write(f"Governance: `{row['governance_status']}`")
        elif title in {"Verification status", "Governance status", "Traceability"}:
            st.subheader(title)
            with st.expander(title, expanded=False):
                st.json(value)
        elif title in {"Alternatives", "Limitations", "Assumptions", "Initial conditions", "Boundary conditions", "Validity conditions", "Invalidity conditions", "Numerical cautions", "Required inputs", "Known inputs"}:
            st.subheader(title)
            _render_simple_list(value)
        else:
            st.subheader(title)
            if isinstance(value, dict):
                st.json(value)
            else:
                _render_simple_list(value) if isinstance(value, list) else st.write(value)


def _render_comparison_table(execution: dict) -> None:
    comparison = execution.get("comparison")
    retrieval_result = execution["retrieval_result"]
    answer = execution["answer"]
    if not comparison or len(retrieval_result.get("candidates", [])) < 2:
        return
    st.subheader("Model comparison")
    st.caption("Higher retrieval score does not automatically mean the model is the best recommendation.")
    st.table(build_comparison_rows(retrieval_result, answer))


def _render_pending_matches(execution: dict) -> None:
    pending_matches = execution["retrieval_result"].get("pending_matches", [])
    if not pending_matches:
        return
    with st.expander("Pending governed leads (not approved answers)", expanded=False):
        st.write("These items are informational only and were not promoted into the governed answer.")
        for item in pending_matches:
            st.write(f"- {item.get('record_name') or item.get('source_record_id')}: {item.get('reason', item.get('decision_action', 'pending'))}")


def _render_pending_candidate_section(execution: dict) -> None:
    candidates = execution.get("pending_candidates", [])
    transparency = execution.get("transparency") or {}
    graph_status = execution.get("graph_status") or {}
    if graph_status.get("accepted_model_count", 0) != 0 or not candidates:
        return
    st.subheader("Pending Engineering Candidates")
    total_candidates = int(transparency.get("total_candidate_count", len(candidates)))
    for line in build_pending_candidate_summary(
        total_candidates=total_candidates,
        shown_candidates=len(candidates),
        approved_count=int(graph_status.get("accepted_model_count", 0)),
    ):
        st.write(line)
    for index, candidate in enumerate(candidates, start=1):
        card = build_pending_candidate_card(candidate, ordinal=index)
        st.markdown(f"**{card['heading']}**")
        st.write("Proposal")
        st.write(card["proposal_title"])
        st.write("Paper")
        st.write(card["paper_title"])
        st.write("Equation")
        st.write(card["equation_label"])
        st.write("Status")
        st.write(card["review_status"])
        if candidate.get("controller_recommendation"):
            st.write("Review Recommendation")
            st.write(candidate["controller_recommendation"])
        st.write("Reason")
        st.write(card["reason_not_approved"])
        st.write("Known Inputs")
        _render_simple_list(card["known_inputs"])
        st.write("Predicted Outputs")
        _render_simple_list(card["predicted_outputs"])
        st.write("Evidence")
        st.write(f"{card['supporting_evidence_count']} supporting passages")
        st.write("Provenance")
        st.write(f"Page {card['page_label']}")
        st.write(f"Section {card['section_title']}")
        st.write("Implementation Notes")
        _render_simple_list(card["implementation_notes"])
        if candidate.get("limitations"):
            st.write("Scientific Limitations")
            _render_simple_list(candidate["limitations"])
        if candidate.get("warnings"):
            st.write("Required Warnings")
            _render_simple_list(candidate["warnings"])
        st.write("Completeness")
        st.write(f"Provenance completeness: {card['provenance_completeness']}")
        st.write(f"Evidence completeness: {card['evidence_completeness']}")
        if candidate.get("equation_or_model_text"):
            with st.expander("Equation or model text", expanded=False):
                st.code(str(candidate["equation_or_model_text"]), language=None)
        with st.expander("Why this candidate is pending", expanded=False):
            st.write(f"Exact lifecycle status: `{candidate.get('lifecycle_status', 'unknown')}`")
            st.write(f"Controller recommendation: `{candidate.get('controller_decision', 'unknown')}`")
            if candidate.get("controller_reasoning"):
                st.write(f"Controller reasoning: {candidate['controller_reasoning']}")
            for item in candidate.get("missing_information", []):
                st.write(f"- Missing information: {item}")
            for item in candidate.get("blocking_issues", []):
                st.write(f"- Blocking issue: {item}")
            for item in candidate.get("requested_revisions", []):
                st.write(f"- Requested revision: {item}")
            if candidate.get("approval_status"):
                st.write(f"- Human approval status: {candidate['approval_status']}")
        with st.expander("Workflow trace", expanded=False):
            for row in build_workflow_trace_rows(candidate):
                st.write(f"- {row['stage']}: `{row['status']}`")
                if row["detail"]:
                    st.write(f"  {row['detail']}")
        with st.expander("Developer Details", expanded=False):
            for label, value in card["developer_details"]:
                st.write(f"{label}: `{value}`")
        if candidate.get("recommended_next_steps"):
            st.write("Suggested next steps:")
            for step in candidate["recommended_next_steps"]:
                st.write(f"- {step}")
        if candidate.get("ranking_explanation"):
            with st.expander("Ranking explanation", expanded=False):
                for item in candidate["ranking_explanation"]:
                    st.write(f"- {item}")


def _render_governed_diagnostics(execution: dict) -> None:
    with st.expander("Developer diagnostics", expanded=False):
        st.json(execution.get("developer_diagnostics", {}))


def _render_governed_view(state: dict) -> None:
    current_graph_status = state.get("graph_status")
    if not current_graph_status:
        try:
            current_graph_status = describe_governed_graph_status()
        except Exception:
            current_graph_status = {"accepted_model_count": 0}
    with st.form("governed_engineering_form"):
        question = st.text_input(
            "Engineering question",
            value=state.get("form_inputs", {}).get("question", ""),
            placeholder="How can I predict pressure for material X at temperature Y?",
        )
        material = st.text_input("Optional material", value=state.get("form_inputs", {}).get("material", ""))
        operating_condition = st.text_input(
            "Optional operating temperature or condition",
            value=state.get("form_inputs", {}).get("operating_condition", ""),
        )
        known_inputs_text = st.text_area(
            "Optional known inputs",
            value=state.get("form_inputs", {}).get("known_inputs_text", ""),
            placeholder="laser power, beam radius, ambient pressure",
        )
        task_type = st.selectbox(
            "Requested task type",
            options=list(GOVERNED_TASK_TYPES.keys()),
            format_func=lambda item: GOVERNED_TASK_TYPES[item],
            index=list(GOVERNED_TASK_TYPES.keys()).index(state.get("form_inputs", DEFAULT_GOVERNED_FORM_STATE).get("task_type", "general_engineering_answer")),
        )
        implementation_requested = st.checkbox(
            "Include implementation guidance",
            value=state.get("form_inputs", {}).get("implementation_requested", False),
        )
        comparison_requested = st.checkbox(
            "Compare multiple governed models when available",
            value=state.get("form_inputs", {}).get("comparison_requested", False),
        )
        maximum_models = st.slider(
            "Maximum models to discuss",
            min_value=1,
            max_value=5,
            value=int(state.get("form_inputs", {}).get("maximum_models", 2)),
            step=1,
        )
        show_pending_knowledge = st.checkbox(
            "Show pending knowledge as informational leads",
            value=state.get("form_inputs", {}).get("show_pending_knowledge", current_graph_status.get("accepted_model_count", 0) == 0),
        )
        maximum_pending_candidates = st.slider(
            "Maximum pending candidates to display",
            min_value=1,
            max_value=5,
            value=int(state.get("form_inputs", {}).get("maximum_pending_candidates", 3)),
            step=1,
        )
        pending_status_filter = st.selectbox(
            "Optional pending-status filter",
            options=["all", "hold_for_more_evidence", "request_revision", "partially_repaired"],
            index=["all", "hold_for_more_evidence", "request_revision", "partially_repaired"].index(
                str(state.get("form_inputs", {}).get("pending_status_filter", "all"))
            ),
        )
        submitted = st.form_submit_button("Run Governed Engineering Query", type="primary")

    if submitted:
        form_state = {
            "question": question,
            "material": material,
            "operating_condition": operating_condition,
            "known_inputs_text": known_inputs_text,
            "task_type": task_type,
            "implementation_requested": implementation_requested,
            "comparison_requested": comparison_requested,
            "maximum_models": maximum_models,
            "show_pending_knowledge": show_pending_knowledge,
            "maximum_pending_candidates": maximum_pending_candidates,
            "pending_status_filter": pending_status_filter,
        }
        state["form_inputs"] = form_state
        state["latest_query"] = question
        try:
            with st.spinner("Running governed engineering retrieval and answer generation..."):
                execution = execute_governed_query(form_state)
            state["latest_retrieval_result"] = execution["retrieval_result"]
            state["latest_answer"] = execution["answer"]
            state["selected_model"] = execution["selected_model"]
            state["artifact_paths"] = execution["artifact_paths"]
            state["developer_diagnostics"] = execution["developer_diagnostics"]
            state["comparison"] = execution.get("comparison")
            state["graph_status"] = execution.get("graph_status")
            state["error"] = None
        except GovernedQueryExecutionError as exc:
            state["latest_retrieval_result"] = None
            state["latest_answer"] = None
            state["selected_model"] = None
            state["artifact_paths"] = {}
            state["developer_diagnostics"] = None
            state["comparison"] = None
            state["graph_status"] = None
            state["error"] = {"message": exc.user_message, "details": exc.details}

    if state.get("error"):
        st.error(state["error"]["message"])
        if state["error"].get("details"):
            with st.expander("Debug details", expanded=False):
                st.code(state["error"]["details"], language="text")

    if not state.get("latest_answer"):
        return

    execution = {
        "answer": state["latest_answer"],
        "retrieval_result": state["latest_retrieval_result"],
        "selected_model": state["selected_model"],
        "comparison": state.get("comparison"),
        "graph_status": state.get("graph_status") or {},
        "artifact_paths": state.get("artifact_paths") or {},
        "developer_diagnostics": state.get("developer_diagnostics") or {},
    }

    _render_status_panel(execution)
    st.caption("Governed artifacts are written to isolated Phase 3 output folders, not to legacy output paths.")
    _render_saved_paths(list(execution["artifact_paths"].values()))
    _render_answer_sections(execution["answer"])
    _render_pending_candidate_section(execution)
    _render_pending_matches(execution)
    _render_comparison_table(execution)
    _render_governed_diagnostics(execution)


def main() -> None:
    if st is None:
        raise RuntimeError(
            "Streamlit is not installed. Install requirements.txt and run the app again."
        )
    st.set_page_config(page_title=APP_TITLE, layout="wide")
    ensure_phase3_session_state(st.session_state)
    st.session_state["review_workbench_state"].update(
        {
            **default_review_workbench_state(),
            **st.session_state.get("review_workbench_state", {}),
        }
    )

    st.title(APP_TITLE)
    st.write(APP_DESCRIPTION)
    st.caption(f"Legacy retrieval outputs are written under `{RETRIEVAL_DIR}`.")

    active_mode = st.radio(
        "Retrieval and answer mode",
        options=[LEGACY_MKG_MODE, GOVERNED_ENGINEERING_MODE, REVIEW_WORKBENCH_MODE],
        index=[LEGACY_MKG_MODE, GOVERNED_ENGINEERING_MODE, REVIEW_WORKBENCH_MODE].index(st.session_state["active_mode"]),
        format_func=lambda mode: MODE_LABELS[mode],
        horizontal=True,
    )
    st.session_state["active_mode"] = active_mode
    st.caption(MODE_DESCRIPTIONS[active_mode])

    if active_mode == LEGACY_MKG_MODE:
        _render_legacy_view(st.session_state["legacy_state"])
    elif active_mode == GOVERNED_ENGINEERING_MODE:
        _render_governed_view(st.session_state["governed_state"])
    else:
        render_review_workbench(st.session_state["review_workbench_state"])


if __name__ == "__main__":
    main()
