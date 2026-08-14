"""Governed chat message rendering helpers."""

from __future__ import annotations

import streamlit as st

from app.streamlit_components import answer_status_metadata, build_answer_sections, build_comparison_rows, build_evidence_rows, build_missing_information_rows
from app.streamlit_components.pending_candidate_view import build_pending_candidate_card, build_pending_candidate_summary
from app.streamlit_components.workflow_trace_view import build_workflow_trace_rows


def _render_simple_list(items) -> None:
    for item in items:
        if isinstance(item, dict):
            label = item.get("label") or item.get("name") or item.get("description") or str(item)
            st.write(f"- {label}")
        else:
            st.write(f"- {item}")


def _render_saved_paths(paths: list[str]) -> None:
    for path in paths:
        st.code(path, language="text")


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
        f"Pending items: `{graph_status.get('pending_count', 0)}`"
    )


def _render_answer_sections(answer: dict) -> None:
    for section in build_answer_sections(answer):
        title = section["title"]
        value = section["value"]
        if title == "Answer summary":
            continue
        if title == "Equation":
            with st.expander("Equation and variables", expanded=False):
                st.code(str(value), language=None)
                for variable in answer.get("variables", []):
                    st.write(f"- {variable.get('name', variable.get('node_id', 'variable'))}")
        elif title == "Missing information":
            with st.expander("Required or missing information", expanded=False):
                for row in build_missing_information_rows(answer):
                    st.write(f"- {row['name']}: {row['reason_required']}")
        elif title == "Implementation guidance":
            with st.expander("Implementation guidance", expanded=False):
                for step in (value or {}).get("ordered_steps", []):
                    st.write(f"- Step {step.get('order')}: {step.get('instruction')}")
        elif title == "Evidence and provenance":
            with st.expander("Evidence and provenance", expanded=False):
                for row in build_evidence_rows(answer):
                    st.write(f"- {row['paper']} p.{row['page']} {row['section']}: {row['evidence_text']}")
        elif title in {"Applicability", "Governance status", "Traceability", "Verification status"}:
            with st.expander(title, expanded=False):
                st.json(value)
        elif title in {"Alternatives", "Limitations", "Assumptions", "Required inputs", "Known inputs", "Initial conditions", "Boundary conditions", "Validity conditions", "Invalidity conditions", "Numerical cautions"}:
            with st.expander(title, expanded=False):
                _render_simple_list(value)


def _render_pending_matches(execution: dict) -> None:
    pending_matches = execution["retrieval_result"].get("pending_matches", [])
    if not pending_matches:
        return
    with st.expander("Review-stage knowledge", expanded=False):
        st.write("These items are informational only and were not promoted into the governed answer.")
        for item in pending_matches:
            st.write(f"- {item.get('record_name') or item.get('source_record_id')}: {item.get('reason', item.get('decision_action', 'pending'))}")


def _render_pending_candidate_section(execution: dict) -> None:
    candidates = execution.get("pending_candidates", [])
    transparency = execution.get("transparency") or {}
    graph_status = execution.get("graph_status") or {}
    if graph_status.get("accepted_model_count", 0) != 0 or not candidates:
        return
    with st.expander("Pending candidate details", expanded=False):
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
            st.write(card["reason_not_approved"])
            for row in build_workflow_trace_rows(candidate):
                st.write(f"- {row['stage']}: `{row['status']}`")


def _render_comparison_table(execution: dict) -> None:
    comparison = execution.get("comparison")
    retrieval_result = execution["retrieval_result"]
    answer = execution["answer"]
    if not comparison or len(retrieval_result.get("candidates", [])) < 2:
        return
    with st.expander("Model comparison", expanded=False):
        st.table(build_comparison_rows(retrieval_result, answer))


def _render_governed_diagnostics(execution: dict) -> None:
    with st.expander("Developer diagnostics", expanded=False):
        st.json(execution.get("developer_diagnostics", {}))


def render_chat_message(message: dict) -> None:
    role = message["role"]
    with st.chat_message(role):
        st.markdown(message["content"])
        if role != "assistant":
            return
        metadata = message.get("metadata", {})
        answer = metadata.get("answer")
        retrieval_result = metadata.get("retrieval_result")
        if not answer or not retrieval_result:
            return
        execution = {
            "answer": answer,
            "retrieval_result": retrieval_result,
            "selected_model": answer.get("selected_model"),
            "comparison": metadata.get("comparison"),
            "graph_status": metadata.get("graph_status", {}),
            "artifact_paths": {str(index): path for index, path in enumerate(message.get("source_artifact_paths", []), start=1)},
            "developer_diagnostics": metadata.get("developer_diagnostics", {}),
            "pending_candidates": metadata.get("pending_candidates", []),
            "transparency": metadata.get("transparency"),
        }
        _render_status_panel(execution)
        _render_answer_sections(answer)
        _render_pending_candidate_section(execution)
        _render_pending_matches(execution)
        _render_comparison_table(execution)
        with st.expander("Engineering details", expanded=False):
            st.write(f"Raw user message: {metadata.get('raw_user_message', '')}")
            st.write(f"Contextualized query: {metadata.get('contextualized_query_text', '')}")
            _render_saved_paths(message.get("source_artifact_paths", []))
        with st.expander("Conversation context", expanded=False):
            for record in metadata.get("context_resolution", []):
                st.write(
                    f"- {record.get('field_name')}: {record.get('value')} "
                    f"({record.get('source_kind')}, {record.get('resolution_method')})"
                )
        follow_ups = metadata.get("follow_up_suggestions", [])
        if follow_ups:
            st.write("Suggested follow-ups:")
            for item in follow_ups:
                st.write(f"- {item}")
        _render_governed_diagnostics(execution)
