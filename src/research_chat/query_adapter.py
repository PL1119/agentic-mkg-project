"""Adapters from chat turns into governed engineering queries."""

from __future__ import annotations

from dataclasses import dataclass

from app.streamlit_components import DEFAULT_GOVERNED_FORM_STATE
from app.streamlit_components.engineering_query_form import build_governed_form_state

from .context import ResolvedConversationContext, resolve_conversation_context
from .models import ResearchChatMessage, ResearchConversation


@dataclass(slots=True)
class ChatQueryAdapterResult:
    raw_user_message: str
    contextualized_query_text: str
    form_state: dict
    resolved_context: ResolvedConversationContext


def _contextualized_query_text(message: ResearchChatMessage, resolved_context: ResolvedConversationContext) -> str:
    parts = [message.content.strip()]
    context = resolved_context.context
    if resolved_context.is_follow_up and context.current_subject:
        parts.append(f"Conversation subject: {context.current_subject}.")
    if context.material:
        parts.append(f"Material: {context.material}.")
    if context.operating_condition:
        parts.append(f"Operating condition: {context.operating_condition}.")
    if context.known_inputs:
        parts.append(f"Known inputs: {', '.join(context.known_inputs)}.")
    return " ".join(item for item in parts if item).strip()


def build_engineering_query_from_chat(
    *,
    conversation: ResearchConversation,
    latest_user_message: ResearchChatMessage,
    advanced_context: dict,
) -> ChatQueryAdapterResult:
    normalized = dict(DEFAULT_GOVERNED_FORM_STATE)
    normalized.update(dict(advanced_context))
    form_state = build_governed_form_state(**normalized)
    resolved_context = resolve_conversation_context(
        previous_context=conversation.active_context,
        latest_message=latest_user_message,
        advanced_context=form_state,
    )
    contextualized = _contextualized_query_text(latest_user_message, resolved_context)
    form_state["question"] = latest_user_message.content
    form_state["raw_user_message"] = latest_user_message.content
    form_state["contextualized_question_override"] = contextualized
    if not str(advanced_context.get("material", "")).strip() and resolved_context.context.material:
        form_state["material"] = resolved_context.context.material
    if not str(advanced_context.get("operating_condition", "")).strip() and resolved_context.context.operating_condition:
        form_state["operating_condition"] = resolved_context.context.operating_condition
    if not form_state.get("known_inputs") and resolved_context.context.known_inputs:
        form_state["known_inputs"] = list(resolved_context.context.known_inputs)
        form_state["known_inputs_text"] = ", ".join(resolved_context.context.known_inputs)
    return ChatQueryAdapterResult(
        raw_user_message=latest_user_message.content,
        contextualized_query_text=contextualized,
        form_state=form_state,
        resolved_context=resolved_context,
    )
