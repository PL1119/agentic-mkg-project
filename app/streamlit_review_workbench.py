"""Streamlit Human Review Workbench for governed engineering candidates."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

try:
    import streamlit as st
except ImportError:  # pragma: no cover
    st = None

from src.engineering_knowledge_approval import (
    ALLOWED_HUMAN_DECISIONS,
    PENDING_FILTER_ALL,
    SORT_REVIEW_READINESS,
    build_candidate_detail,
    build_human_decision_document,
    load_review_queue,
    submit_review_workbench_decision,
)
from src.engineering_knowledge_approval.constants import GRAPH_OUTPUT_ROOT, OUTPUT_ROOT
from src.engineering_knowledge_approval.validation import validate_human_approval_decision


FILTER_LABELS = {
    PENDING_FILTER_ALL: "All pending candidates",
    "recommended_approve": "Recommended approval",
    "recommended_approve_with_limitations": "Recommended approval with limitations",
    "recommended_reject": "Recommended rejection",
    "recommended_revision": "Recommended revision",
    "insufficient_evidence": "Insufficient evidence",
}

SORT_LABELS = {
    "model_name": "Model name",
    SORT_REVIEW_READINESS: "Review readiness",
    "blocker_count": "Number of blockers",
    "source_paper": "Source paper",
    "controller_recommendation": "Controller recommendation",
}


def _candidate_accepts_new_human_decision(candidate: dict[str, Any]) -> bool:
    approval_decision = candidate.get("approval_decision")
    approval_decision_path = candidate.get("approval_decision_path")
    return not approval_decision and not approval_decision_path


def default_review_workbench_state() -> dict[str, Any]:
    return {
        "queue_filter": PENDING_FILTER_ALL,
        "sort_key": SORT_REVIEW_READINESS,
        "source_paper_filter": "all",
        "physical_phenomenon_filter": "all",
        "selected_candidate_id": None,
        "preview": None,
        "submission_result": None,
        "error": None,
    }


def load_workbench_snapshot(*, graph_output_root: Path = GRAPH_OUTPUT_ROOT) -> dict[str, Any]:
    return load_review_queue(graph_output_root=graph_output_root)


def _parse_multiline_items(value: str) -> list[str]:
    return [line.strip() for line in str(value or "").splitlines() if line.strip()]


def _render_queue_table(queue: list[dict[str, Any]]) -> None:
    rows = []
    for item in queue:
        rows.append(
            {
                "Model": item.get("model_name"),
                "Record ID": item.get("candidate_id"),
                "Phenomenon": item.get("modeled_phenomenon"),
                "Source Paper": item.get("source_paper"),
                "Page": item.get("page"),
                "Section": item.get("section"),
                "Recommendation": item.get("controller_recommendation"),
                "Lifecycle": item.get("lifecycle_status"),
                "Blockers": item.get("unresolved_blocker_count"),
                "Evidence Completeness": item.get("evidence_completeness"),
                "Packet": "yes" if item.get("review_packet_available") else "no",
                "Template": "yes" if item.get("decision_template_available") else "no",
            }
        )
    st.dataframe(rows, use_container_width=True, hide_index=True)


def _render_quantity_table(title: str, rows: list[dict[str, str]]) -> None:
    st.write(title)
    if not rows:
        st.write("Not available")
        return
    st.table(rows)


def _render_string_list(title: str, values: list[str]) -> None:
    st.write(title)
    if not values:
        st.write("Not available")
        return
    for value in values:
        st.write(f"- {value}")


def _render_candidate_detail(detail: dict[str, Any]) -> None:
    identity = detail["identity"]
    mathematical = detail["mathematical_representation"]
    scientific = detail["scientific_meaning"]
    evidence = detail["evidence_and_provenance"]
    guidance = detail["review_guidance"]

    st.subheader("Identity")
    st.write(f"Model name: `{identity['model_name']}`")
    st.write(f"Stable record ID: `{identity['record_id']}`")
    st.write(f"Lifecycle status: `{identity['lifecycle_status']}`")
    st.write(f"Controller recommendation: `{identity['controller_recommendation']}`")

    st.subheader("Mathematical Representation")
    if mathematical.get("renderable_latex"):
        try:
            st.latex(str(mathematical["renderable_latex"]))
        except Exception:
            st.caption("Stored equation could not be rendered as LaTeX; showing raw text instead.")
    if mathematical.get("equation_text"):
        st.code(str(mathematical["equation_text"]), language=None)
    if mathematical.get("normalized_equation") and mathematical.get("normalized_equation") != mathematical.get("equation_text"):
        st.write("Normalized equation")
        st.code(str(mathematical["normalized_equation"]), language=None)
    _render_quantity_table("Variables", mathematical.get("variables", []))
    _render_quantity_table("Parameters", mathematical.get("parameters", []))
    _render_quantity_table("Outputs", mathematical.get("outputs", []))
    _render_string_list("Required inputs", mathematical.get("required_inputs", []))
    _render_string_list("Units where stated", mathematical.get("expected_units", []))

    st.subheader("Scientific Meaning")
    st.write(f"Physical phenomenon: {scientific.get('physical_phenomenon') or 'Not available'}")
    st.write(f"Intended output: {scientific.get('intended_output') or 'Not available'}")
    _render_string_list("Required inputs", scientific.get("required_inputs", []))
    _render_string_list("Stated assumptions", scientific.get("assumptions", []))
    _render_string_list("Boundary conditions", scientific.get("boundary_conditions", []))
    _render_string_list("Initial conditions", scientific.get("initial_conditions", []))
    _render_string_list("Applicability conditions", scientific.get("applicability_conditions", []))
    _render_string_list("Invalidity conditions", scientific.get("invalidity_conditions", []))
    _render_string_list("Material context", scientific.get("material_context", []))
    _render_string_list("Process context", scientific.get("process_context", []))
    _render_string_list("Stated limitations", scientific.get("limitations", []))

    st.subheader("Evidence And Provenance")
    st.write(f"Source paper ID: `{evidence.get('paper_id') or 'unknown'}`")
    st.write(f"Source paper title: {evidence.get('paper_title') or 'Not available'}")
    st.write(f"Page: {evidence.get('page') or 'Not available'}")
    st.write(f"Section: {evidence.get('section') or 'Not available'}")
    st.write(f"Chunk or evidence ID: {evidence.get('chunk_id') or 'Not available'}")
    st.write(f"Verifier findings: {evidence.get('verifier_findings') or 'Not available'}")
    st.write(f"Evidence strength: {evidence.get('evidence_strength') or 'unknown'}")
    st.write(f"Source-record IDs: {', '.join(evidence.get('source_record_ids', [])) or 'Not available'}")
    with st.expander("Direct quotation or exact evidence", expanded=False):
        for row in evidence.get("direct_evidence", []):
            st.write(f"- {row['field_path']}: {row['exact_text']}")
    with st.expander("Paraphrased evidence", expanded=False):
        for row in evidence.get("paraphrased_evidence", []):
            st.write(f"- {row['field_path']}: {row['paraphrase_text']}")
    with st.expander("Inferred metadata", expanded=False):
        for row in evidence.get("inferred_metadata", []):
            st.write(f"- {row['field_path']}: {row['inferred_text']}")
            if row.get("rationale"):
                st.write(f"  Rationale: {row['rationale']}")
    with st.expander("Missing information", expanded=False):
        for row in evidence.get("missing_information", []):
            st.write(f"- {row['field_path']}: support `{row['support_label']}`")

    st.subheader("Review Guidance")
    st.write(f"Controller recommendation: `{guidance.get('controller_recommendation') or 'unknown'}`")
    _render_string_list("Recommended use", guidance.get("recommended_use", []))
    _render_string_list("Prohibited use", guidance.get("prohibited_use", []))
    _render_string_list("Unresolved blockers", guidance.get("unresolved_blockers", []))
    _render_string_list("Missing information", guidance.get("missing_information", []))
    with st.expander("Suggested approval limitations", expanded=False):
        st.json(guidance.get("suggested_approval_limitations", []))
    _render_string_list("Reviewer checklist", guidance.get("reviewer_checklist", []))


def render_review_workbench(state: dict[str, Any]) -> None:
    st.subheader("Human Review Workbench")
    st.caption(
        "AI and controller outputs are recommendations only. A human reviewer makes the final decision, "
        "and no record enters the approved graph until a valid human decision is submitted and validated."
    )
    snapshot = load_review_queue(
        graph_output_root=GRAPH_OUTPUT_ROOT,
        queue_filter=state.get("queue_filter", PENDING_FILTER_ALL),
        sort_key=state.get("sort_key", SORT_REVIEW_READINESS),
        source_paper=state.get("source_paper_filter", "all"),
        physical_phenomenon=state.get("physical_phenomenon_filter", "all"),
    )
    queue = snapshot["queue"]

    st.write("Review queue")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        state["queue_filter"] = st.selectbox(
            "Filter",
            options=list(FILTER_LABELS.keys()),
            index=list(FILTER_LABELS.keys()).index(state.get("queue_filter", PENDING_FILTER_ALL)),
            format_func=lambda item: FILTER_LABELS[item],
        )
    with col2:
        state["sort_key"] = st.selectbox(
            "Sort by",
            options=list(SORT_LABELS.keys()),
            index=list(SORT_LABELS.keys()).index(state.get("sort_key", SORT_REVIEW_READINESS)),
            format_func=lambda item: SORT_LABELS[item],
        )
    with col3:
        source_options = ["all"] + snapshot["available_source_papers"]
        current_source = state.get("source_paper_filter", "all")
        if current_source not in source_options:
            current_source = "all"
        state["source_paper_filter"] = st.selectbox("Source paper", options=source_options, index=source_options.index(current_source))
    with col4:
        phenomenon_options = ["all"] + snapshot["available_phenomena"]
        current_phenomenon = state.get("physical_phenomenon_filter", "all")
        if current_phenomenon not in phenomenon_options:
            current_phenomenon = "all"
        state["physical_phenomenon_filter"] = st.selectbox("Physical phenomenon", options=phenomenon_options, index=phenomenon_options.index(current_phenomenon))

    snapshot = load_review_queue(
        graph_output_root=GRAPH_OUTPUT_ROOT,
        queue_filter=state.get("queue_filter", PENDING_FILTER_ALL),
        sort_key=state.get("sort_key", SORT_REVIEW_READINESS),
        source_paper=state.get("source_paper_filter", "all"),
        physical_phenomenon=state.get("physical_phenomenon_filter", "all"),
    )
    queue = snapshot["queue"]
    _render_queue_table(queue)

    if not queue:
        st.info("No review candidates matched the current filters.")
        return

    candidate_ids = [item["candidate_id"] for item in queue]
    selected_candidate_id = state.get("selected_candidate_id")
    if selected_candidate_id not in candidate_ids:
        selected_candidate_id = candidate_ids[0]
    state["selected_candidate_id"] = st.selectbox(
        "Selected candidate",
        options=candidate_ids,
        index=candidate_ids.index(selected_candidate_id),
        format_func=lambda record_id: next(
            f"{item['model_name']} | {item['candidate_id']} | {item['source_paper']}"
            for item in queue
            if item["candidate_id"] == record_id
        ),
    )
    selected_entry = next(item for item in queue if item["candidate_id"] == state["selected_candidate_id"])
    detail = build_candidate_detail(state["selected_candidate_id"])
    _render_candidate_detail(detail)

    if state.get("submission_result"):
        result = state["submission_result"]
        st.success("Human decision submitted successfully.")
        st.write(f"Decision artifact path: `{result['decision_path']}`")
        st.write(f"Validation outcome: `{result['validation_outcome']}`")
        st.write(f"Resulting lifecycle status: `{result['resulting_lifecycle_status']}`")
        st.write(f"Graph materialization occurred: `{result['materialized']}`")
        st.write(f"Graph version: `{result.get('graph_version') or 'none'}`")
        st.write(f"Audit log path: `{result['audit_log_path']}`")

    if state.get("error"):
        st.error(state["error"])

    if selected_entry.get("lifecycle_status") != "PENDING":
        st.info(
            "The controller has marked this candidate as non-pending for governed promotion. "
            "Human review can still proceed when no prior human decision artifact exists."
        )

    if not _candidate_accepts_new_human_decision(selected_entry.get("candidate", {})):
        st.info("This candidate already has a non-pending lifecycle state. New duplicate active decisions are not supported.")
        return

    packet = detail["packet"]
    st.subheader("Human Decision Form")
    reviewer_name = st.text_input("Reviewer name", value="", key=f"reviewer_name_{state['selected_candidate_id']}")
    reviewer_role = st.text_input("Reviewer role", value="", key=f"reviewer_role_{state['selected_candidate_id']}")
    review_date = st.date_input("Review date", key=f"review_date_{state['selected_candidate_id']}").isoformat()
    decision = st.selectbox("Decision", options=ALLOWED_HUMAN_DECISIONS, key=f"decision_{state['selected_candidate_id']}")
    rationale = st.text_area("Rationale", value="", key=f"rationale_{state['selected_candidate_id']}")
    limitations_text = st.text_area("Accepted limitations", value="", key=f"limitations_{state['selected_candidate_id']}", help="Required for APPROVE_WITH_LIMITATIONS. One line per limitation.")
    revisions_text = st.text_area("Requested revisions", value="", key=f"revisions_{state['selected_candidate_id']}", help="Required for REQUEST_REVISION. One line per requested revision.")
    comments = st.text_area("Comments", value="", key=f"comments_{state['selected_candidate_id']}")

    preview_clicked = st.button("Review Decision", key=f"preview_{state['selected_candidate_id']}")
    if preview_clicked:
        decision_document = build_human_decision_document(
            packet,
            reviewer_name=reviewer_name,
            reviewer_role=reviewer_role,
            review_date=review_date,
            decision=decision,
            rationale=rationale,
            accepted_limitations=_parse_multiline_items(limitations_text),
            requested_revisions=_parse_multiline_items(revisions_text),
            comments=comments,
        )
        preview_errors = validate_human_approval_decision(decision_document, packet=packet)
        if not review_date:
            preview_errors.append("review_date is required")
        state["preview"] = {
            "document": decision_document,
            "errors": preview_errors,
            "summary": {
                "model_name": packet.get("candidate_name"),
                "reviewer_name": reviewer_name,
                "reviewer_role": reviewer_role,
                "decision": decision,
                "rationale": rationale,
                "accepted_limitations": _parse_multiline_items(limitations_text),
                "requested_revisions": _parse_multiline_items(revisions_text),
                "comments": comments,
            },
        }
        state["error"] = None
        state["submission_result"] = None

    preview = state.get("preview")
    if preview and preview.get("document", {}).get("candidate_record_id") == state["selected_candidate_id"]:
        st.subheader("Confirmation")
        st.write(f"Selected model: `{preview['summary']['model_name']}`")
        st.write(f"Reviewer name: `{preview['summary']['reviewer_name']}`")
        st.write(f"Reviewer role: `{preview['summary']['reviewer_role']}`")
        st.write(f"Decision: `{preview['summary']['decision']}`")
        st.write(f"Rationale: {preview['summary']['rationale'] or 'Not provided'}")
        _render_string_list("Limitations", preview["summary"].get("accepted_limitations", []))
        _render_string_list("Requested revisions", preview["summary"].get("requested_revisions", []))
        if preview["summary"].get("comments"):
            st.write(f"Comments: {preview['summary']['comments']}")
        st.warning("This decision may affect governed graph materialization.")
        if preview.get("errors"):
            st.error("Validation issues:")
            for item in preview["errors"]:
                st.write(f"- {item}")
        confirmation = st.checkbox(
            "I confirm that I am the human reviewer making this decision and that I have reviewed the displayed evidence.",
            key=f"confirm_{state['selected_candidate_id']}",
        )
        submit_clicked = st.button("Confirm And Submit Decision", key=f"submit_{state['selected_candidate_id']}")
        if submit_clicked:
            try:
                result = submit_review_workbench_decision(
                    packet,
                    reviewer_name=reviewer_name,
                    reviewer_role=reviewer_role,
                    review_date=review_date,
                    decision=decision,
                    rationale=rationale,
                    accepted_limitations=_parse_multiline_items(limitations_text),
                    requested_revisions=_parse_multiline_items(revisions_text),
                    comments=comments,
                    confirmed=confirmation,
                    output_root=OUTPUT_ROOT,
                    graph_output_root=GRAPH_OUTPUT_ROOT,
                )
                state["submission_result"] = result
                state["preview"] = None
                state["error"] = None
            except Exception as exc:  # pragma: no cover - defensive UI path
                state["submission_result"] = None
                state["error"] = str(exc)
    with st.expander("Preview decision document", expanded=False):
        if preview:
            st.json(preview["document"])
        else:
            st.write("No preview generated yet.")
