"""Optional advanced engineering context controls."""

from __future__ import annotations

import streamlit as st

from app.streamlit_components import DEFAULT_GOVERNED_FORM_STATE, GOVERNED_TASK_TYPES, normalize_known_inputs


def render_context_summary(context: dict) -> str:
    parts = []
    if context.get("current_subject"):
        parts.append(f"Subject: {context['current_subject']}")
    if context.get("material"):
        parts.append(f"Material: {context['material']}")
    if context.get("operating_condition"):
        parts.append(f"Condition: {context['operating_condition']}")
    return " | ".join(parts)


def render_advanced_engineering_context(form_inputs: dict) -> dict:
    state = dict(DEFAULT_GOVERNED_FORM_STATE)
    state.update(form_inputs or {})
    with st.expander("Advanced engineering context", expanded=False):
        material = st.text_input("Material", value=state.get("material", ""), key="chat_material")
        operating_condition = st.text_input(
            "Operating temperature / condition",
            value=state.get("operating_condition", ""),
            key="chat_operating_condition",
        )
        known_inputs_text = st.text_area(
            "Known inputs",
            value=state.get("known_inputs_text", ""),
            key="chat_known_inputs_text",
            placeholder="laser power, beam radius, ambient pressure",
        )
        task_type = st.selectbox(
            "Requested task type",
            options=list(GOVERNED_TASK_TYPES.keys()),
            format_func=lambda item: GOVERNED_TASK_TYPES[item],
            index=list(GOVERNED_TASK_TYPES.keys()).index(state.get("task_type", DEFAULT_GOVERNED_FORM_STATE["task_type"])),
            key="chat_task_type",
        )
        implementation_requested = st.checkbox(
            "Include implementation guidance",
            value=state.get("implementation_requested", False),
            key="chat_implementation_requested",
        )
        comparison_requested = st.checkbox(
            "Compare models",
            value=state.get("comparison_requested", False),
            key="chat_comparison_requested",
        )
        maximum_models = st.slider(
            "Maximum models",
            min_value=1,
            max_value=5,
            value=int(state.get("maximum_models", 2)),
            step=1,
            key="chat_maximum_models",
        )
        show_pending_knowledge = st.checkbox(
            "Show pending informational knowledge",
            value=state.get("show_pending_knowledge", True),
            key="chat_show_pending_knowledge",
        )
        maximum_pending_candidates = st.slider(
            "Maximum pending candidates",
            min_value=1,
            max_value=5,
            value=int(state.get("maximum_pending_candidates", 3)),
            step=1,
            key="chat_maximum_pending_candidates",
        )
        pending_status_filter = st.selectbox(
            "Pending-status filtering",
            options=["all", "hold_for_more_evidence", "request_revision", "partially_repaired"],
            index=["all", "hold_for_more_evidence", "request_revision", "partially_repaired"].index(
                str(state.get("pending_status_filter", "all"))
            ),
            key="chat_pending_status_filter",
        )
    return {
        "material": material,
        "operating_condition": operating_condition,
        "known_inputs_text": known_inputs_text,
        "known_inputs": normalize_known_inputs(known_inputs_text),
        "task_type": task_type,
        "implementation_requested": implementation_requested,
        "comparison_requested": comparison_requested,
        "maximum_models": maximum_models,
        "show_pending_knowledge": show_pending_knowledge,
        "maximum_pending_candidates": maximum_pending_candidates,
        "pending_status_filter": pending_status_filter,
    }
