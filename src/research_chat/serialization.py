"""Serialization helpers for research chat conversations."""

from __future__ import annotations

from dataclasses import asdict

from .models import ContextResolutionRecord, ConversationContext, ResearchChatMessage, ResearchConversation


def message_to_dict(message: ResearchChatMessage) -> dict:
    return asdict(message)


def context_to_dict(context: ConversationContext) -> dict:
    return asdict(context)


def conversation_to_dict(conversation: ResearchConversation) -> dict:
    return asdict(conversation)


def message_from_dict(payload: dict) -> ResearchChatMessage:
    return ResearchChatMessage(
        role=payload["role"],
        content=payload["content"],
        message_type=payload["message_type"],
        conversation_id=payload["conversation_id"],
        message_id=payload.get("message_id", ""),
        created_at=payload.get("created_at", ""),
        engineering_query_id=payload.get("engineering_query_id", ""),
        retrieval_result_id=payload.get("retrieval_result_id", ""),
        answer_id=payload.get("answer_id", ""),
        source_artifact_paths=list(payload.get("source_artifact_paths", [])),
        metadata=dict(payload.get("metadata", {})),
        schema_version=payload.get("schema_version", ""),
    )


def context_from_dict(payload: dict) -> ConversationContext:
    records = [
        ContextResolutionRecord(
            field_name=item.get("field_name", ""),
            value=item.get("value"),
            source_message_id=item.get("source_message_id", ""),
            source_kind=item.get("source_kind", ""),
            resolution_method=item.get("resolution_method", ""),
            confidence=item.get("confidence", "deterministic"),
        )
        for item in payload.get("resolution_records", [])
    ]
    return ConversationContext(
        current_subject=payload.get("current_subject", ""),
        material=payload.get("material", ""),
        operating_condition=payload.get("operating_condition", ""),
        known_inputs=list(payload.get("known_inputs", [])),
        requested_task=payload.get("requested_task", ""),
        previous_engineering_query=dict(payload.get("previous_engineering_query", {})),
        selected_candidate_ids=list(payload.get("selected_candidate_ids", [])),
        previous_answer_outcome=payload.get("previous_answer_outcome", ""),
        latest_user_message_id=payload.get("latest_user_message_id", ""),
        latest_assistant_message_id=payload.get("latest_assistant_message_id", ""),
        contextualized_query_text=payload.get("contextualized_query_text", ""),
        resolution_records=records,
    )


def conversation_from_dict(payload: dict) -> ResearchConversation:
    return ResearchConversation(
        mode=payload["mode"],
        conversation_id=payload.get("conversation_id", ""),
        title=payload.get("title", "New Chat"),
        created_at=payload.get("created_at", ""),
        updated_at=payload.get("updated_at", ""),
        messages=[message_from_dict(item) for item in payload.get("messages", [])],
        active_context=context_from_dict(payload.get("active_context", {})),
        schema_version=payload.get("schema_version", ""),
    )
