"""Conversation lifecycle helpers for governed research chat."""

from __future__ import annotations

from .models import ConversationContext, ResearchChatMessage, ResearchConversation, utc_timestamp


def create_conversation(mode: str) -> ResearchConversation:
    return ResearchConversation(mode=mode)


def clear_conversation(conversation: ResearchConversation) -> ResearchConversation:
    conversation.messages = []
    conversation.active_context = ConversationContext()
    conversation.title = "New Chat"
    conversation.updated_at = utc_timestamp()
    return conversation


def update_title_from_message(conversation: ResearchConversation, message_content: str) -> None:
    if conversation.title != "New Chat":
        return
    condensed = " ".join(message_content.strip().split())
    if not condensed:
        return
    conversation.title = condensed[:60].rstrip(" .,;:!?")


def append_message(conversation: ResearchConversation, message: ResearchChatMessage) -> ResearchChatMessage:
    conversation.messages.append(message)
    conversation.updated_at = utc_timestamp()
    if message.role == "user":
        update_title_from_message(conversation, message.content)
        conversation.active_context.latest_user_message_id = message.message_id
    if message.role == "assistant":
        conversation.active_context.latest_assistant_message_id = message.message_id
    return message


def build_message(
    conversation: ResearchConversation,
    *,
    role: str,
    content: str,
    message_type: str,
    metadata: dict | None = None,
    engineering_query_id: str = "",
    retrieval_result_id: str = "",
    answer_id: str = "",
    source_artifact_paths: list[str] | None = None,
) -> ResearchChatMessage:
    return ResearchChatMessage(
        role=role,
        content=content,
        message_type=message_type,
        conversation_id=conversation.conversation_id,
        metadata=dict(metadata or {}),
        engineering_query_id=engineering_query_id,
        retrieval_result_id=retrieval_result_id,
        answer_id=answer_id,
        source_artifact_paths=list(source_artifact_paths or []),
    )
