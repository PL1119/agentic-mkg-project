"""Deterministic conversational context resolution."""

from __future__ import annotations

from dataclasses import dataclass

from .models import ContextResolutionRecord, ConversationContext, ResearchChatMessage


FOLLOW_UP_MARKERS = (
    " it ",
    " this ",
    " that ",
    " those ",
    " these ",
    " them ",
    "what inputs",
    "which inputs",
    "show me the supporting evidence",
    "show the source evidence",
    "what information is still missing",
    "what evidence is still missing",
    "compare available models",
    "what assumptions",
    "when should this equation",
)


@dataclass(slots=True)
class ResolvedConversationContext:
    context: ConversationContext
    is_follow_up: bool


def _record(
    *,
    field_name: str,
    value,
    source_message_id: str,
    source_kind: str,
    resolution_method: str,
) -> ContextResolutionRecord:
    return ContextResolutionRecord(
        field_name=field_name,
        value=value,
        source_message_id=source_message_id,
        source_kind=source_kind,
        resolution_method=resolution_method,
        confidence="deterministic",
    )


def is_follow_up_message(message: str, previous_context: ConversationContext) -> bool:
    subject = previous_context.current_subject.strip()
    if not subject:
        return False
    normalized = f" {' '.join(message.lower().split())} "
    if any(marker in normalized for marker in FOLLOW_UP_MARKERS):
        return True
    return len(message.split()) <= 7


def resolve_conversation_context(
    *,
    previous_context: ConversationContext,
    latest_message: ResearchChatMessage,
    advanced_context: dict,
) -> ResolvedConversationContext:
    is_follow_up = is_follow_up_message(latest_message.content, previous_context)
    records: list[ContextResolutionRecord] = []

    if is_follow_up and previous_context.current_subject:
        current_subject = previous_context.current_subject
        records.append(
            _record(
                field_name="current_subject",
                value=current_subject,
                source_message_id=previous_context.latest_user_message_id,
                source_kind="inherited",
                resolution_method="follow_up_subject_inheritance",
            )
        )
    else:
        current_subject = latest_message.content
        records.append(
            _record(
                field_name="current_subject",
                value=current_subject,
                source_message_id=latest_message.message_id,
                source_kind="user_message",
                resolution_method="latest_message_subject",
            )
        )

    material = str(advanced_context.get("material", "")).strip()
    if material:
        records.append(
            _record(
                field_name="material",
                value=material,
                source_message_id=latest_message.message_id,
                source_kind="advanced_context",
                resolution_method="explicit_override",
            )
        )
    else:
        material = previous_context.material
        if material:
            records.append(
                _record(
                    field_name="material",
                    value=material,
                    source_message_id=previous_context.latest_user_message_id,
                    source_kind="inherited",
                    resolution_method="carry_forward",
                )
            )

    operating_condition = str(advanced_context.get("operating_condition", "")).strip()
    if operating_condition:
        records.append(
            _record(
                field_name="operating_condition",
                value=operating_condition,
                source_message_id=latest_message.message_id,
                source_kind="advanced_context",
                resolution_method="explicit_override",
            )
        )
    else:
        operating_condition = previous_context.operating_condition
        if operating_condition:
            records.append(
                _record(
                    field_name="operating_condition",
                    value=operating_condition,
                    source_message_id=previous_context.latest_user_message_id,
                    source_kind="inherited",
                    resolution_method="carry_forward",
                )
            )

    advanced_known_inputs = list(advanced_context.get("known_inputs", []))
    if advanced_known_inputs:
        known_inputs = advanced_known_inputs
        records.append(
            _record(
                field_name="known_inputs",
                value=known_inputs,
                source_message_id=latest_message.message_id,
                source_kind="advanced_context",
                resolution_method="explicit_override",
            )
        )
    else:
        known_inputs = list(previous_context.known_inputs)
        if known_inputs:
            records.append(
                _record(
                    field_name="known_inputs",
                    value=known_inputs,
                    source_message_id=previous_context.latest_user_message_id,
                    source_kind="inherited",
                    resolution_method="carry_forward",
                )
            )

    requested_task = str(advanced_context.get("task_type", "")).strip() or previous_context.requested_task
    if requested_task:
        records.append(
            _record(
                field_name="requested_task",
                value=requested_task,
                source_message_id=latest_message.message_id if advanced_context.get("task_type") else previous_context.latest_user_message_id,
                source_kind="advanced_context" if advanced_context.get("task_type") else "inherited",
                resolution_method="explicit_override" if advanced_context.get("task_type") else "carry_forward",
            )
        )

    return ResolvedConversationContext(
        context=ConversationContext(
            current_subject=current_subject,
            material=material,
            operating_condition=operating_condition,
            known_inputs=known_inputs,
            requested_task=requested_task,
            previous_engineering_query=dict(previous_context.previous_engineering_query),
            selected_candidate_ids=list(previous_context.selected_candidate_ids),
            previous_answer_outcome=previous_context.previous_answer_outcome,
            latest_user_message_id=latest_message.message_id,
            latest_assistant_message_id=previous_context.latest_assistant_message_id,
            contextualized_query_text=previous_context.contextualized_query_text,
            resolution_records=records,
        ),
        is_follow_up=is_follow_up,
    )
