"""Conversation data models for the governed research chat UI."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from typing import Any
from uuid import uuid4


SCHEMA_VERSION = "phase4a.v1"


def utc_timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def generate_conversation_id() -> str:
    return f"rc_{uuid4().hex}"


def generate_message_id() -> str:
    return f"msg_{uuid4().hex}"


@dataclass(slots=True)
class ContextResolutionRecord:
    field_name: str
    value: Any
    source_message_id: str = ""
    source_kind: str = ""
    resolution_method: str = ""
    confidence: str = "deterministic"


@dataclass(slots=True)
class ConversationContext:
    current_subject: str = ""
    material: str = ""
    operating_condition: str = ""
    known_inputs: list[str] = field(default_factory=list)
    requested_task: str = ""
    previous_engineering_query: dict[str, Any] = field(default_factory=dict)
    selected_candidate_ids: list[str] = field(default_factory=list)
    previous_answer_outcome: str = ""
    latest_user_message_id: str = ""
    latest_assistant_message_id: str = ""
    contextualized_query_text: str = ""
    resolution_records: list[ContextResolutionRecord] = field(default_factory=list)


@dataclass(slots=True)
class ResearchChatMessage:
    role: str
    content: str
    message_type: str
    conversation_id: str
    message_id: str = field(default_factory=generate_message_id)
    created_at: str = field(default_factory=utc_timestamp)
    engineering_query_id: str = ""
    retrieval_result_id: str = ""
    answer_id: str = ""
    source_artifact_paths: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    schema_version: str = SCHEMA_VERSION


@dataclass(slots=True)
class ResearchConversation:
    mode: str
    conversation_id: str = field(default_factory=generate_conversation_id)
    title: str = "New Chat"
    created_at: str = field(default_factory=utc_timestamp)
    updated_at: str = field(default_factory=utc_timestamp)
    messages: list[ResearchChatMessage] = field(default_factory=list)
    active_context: ConversationContext = field(default_factory=ConversationContext)
    schema_version: str = SCHEMA_VERSION
