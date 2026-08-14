"""Adapters from governed backend outputs into chat messages."""

from __future__ import annotations

from dataclasses import asdict

from .followups import build_follow_up_suggestions
from .models import ConversationContext
from .query_adapter import ChatQueryAdapterResult


def build_assistant_message_content(execution: dict) -> str:
    answer = execution["answer"]
    graph_status = execution.get("graph_status", {})
    outcome = answer.get("outcome", "")
    if outcome == "NO_APPROVED_KNOWLEDGE":
        lines = [
            "I cannot provide an approved engineering recommendation from the governed knowledge base yet because no Controller-approved model is available for this request.",
            "Relevant review-stage knowledge may exist, but it is not authoritative.",
        ]
        if answer.get("answer_summary"):
            lines.append(answer["answer_summary"])
        if graph_status.get("pending_count"):
            lines.append(f"Review-stage items available: {graph_status['pending_count']}.")
        return "\n\n".join(lines)

    lines = []
    if answer.get("answer_summary"):
        lines.append(answer["answer_summary"])
    if answer.get("selected_model", {}).get("candidate_name"):
        lines.append(f"Selected model: {answer['selected_model']['candidate_name']}.")
    if answer.get("why_it_is_relevant"):
        lines.append(answer["why_it_is_relevant"])
    if answer.get("missing_information"):
        first = answer["missing_information"][0]
        lines.append(f"Missing information: {first.get('name', 'additional inputs')} are still needed.")
    if answer.get("limitations"):
        lines.append(f"Limitation: {answer['limitations'][0]}")
    return "\n\n".join(lines)


def build_assistant_message_metadata(execution: dict, adapter_result: ChatQueryAdapterResult) -> dict:
    return {
        "answer": execution["answer"],
        "retrieval_result": execution["retrieval_result"],
        "graph_status": execution.get("graph_status", {}),
        "comparison": execution.get("comparison"),
        "pending_candidates": execution.get("pending_candidates", []),
        "transparency": execution.get("transparency"),
        "developer_diagnostics": execution.get("developer_diagnostics", {}),
        "follow_up_suggestions": build_follow_up_suggestions(execution["answer"], execution["retrieval_result"]),
        "context_resolution": [asdict(record) for record in adapter_result.resolved_context.context.resolution_records],
        "contextualized_query_text": adapter_result.contextualized_query_text,
        "raw_user_message": adapter_result.raw_user_message,
    }


def update_context_from_execution(
    context: ConversationContext,
    *,
    adapter_result: ChatQueryAdapterResult,
    execution: dict,
    assistant_message_id: str,
) -> ConversationContext:
    answer = execution["answer"]
    retrieval_query = execution["retrieval_result"].get("query", {})
    context.current_subject = adapter_result.resolved_context.context.current_subject
    context.material = adapter_result.resolved_context.context.material
    context.operating_condition = adapter_result.resolved_context.context.operating_condition
    context.known_inputs = list(adapter_result.form_state.get("known_inputs", []))
    context.requested_task = str(adapter_result.form_state.get("task_type", ""))
    context.previous_engineering_query = dict(retrieval_query)
    context.selected_candidate_ids = list(answer.get("support_bundle_ids", []))
    context.previous_answer_outcome = str(answer.get("outcome", ""))
    context.latest_assistant_message_id = assistant_message_id
    context.contextualized_query_text = adapter_result.contextualized_query_text
    context.resolution_records = list(adapter_result.resolved_context.context.resolution_records)
    return context
