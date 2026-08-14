"""Research chat foundation for the governed engineering assistant."""

from .conversation import append_message, build_message, clear_conversation, create_conversation
from .models import ConversationContext, ResearchChatMessage, ResearchConversation
from .query_adapter import ChatQueryAdapterResult, build_engineering_query_from_chat
from .response_adapter import (
    build_assistant_message_content,
    build_assistant_message_metadata,
    update_context_from_execution,
)
from .serialization import conversation_from_dict, conversation_to_dict, message_from_dict, message_to_dict

__all__ = [
    "append_message",
    "build_assistant_message_content",
    "build_assistant_message_metadata",
    "build_engineering_query_from_chat",
    "build_message",
    "clear_conversation",
    "conversation_from_dict",
    "conversation_to_dict",
    "ConversationContext",
    "create_conversation",
    "ChatQueryAdapterResult",
    "message_from_dict",
    "message_to_dict",
    "ResearchChatMessage",
    "ResearchConversation",
    "update_context_from_execution",
]
