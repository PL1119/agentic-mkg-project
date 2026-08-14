# Phase 4A Conversational UI

## Objective

Phase 4A converts the `Governed Engineering Assistant` mode from a form-first interaction into a conversational research assistant surface while preserving the existing deterministic governed engineering backend.

This phase does not add:

- persistent multi-chat storage
- authentication or multi-user support
- PDF upload
- vector retrieval
- embeddings
- external API or LLM usage
- governance bypasses

## Before / After

Before Phase 4A:

- the governed mode was a single form submission workflow
- the question field and structured controls were the primary interaction surface
- follow-up questions had no explicit in-memory conversation model

After Phase 4A:

- the governed mode is chat-first
- the main question entry point is `st.chat_input(...)`
- advanced structured fields are still available, but optional
- the current conversation is stored in Streamlit session state using a dedicated conversation model
- follow-up turns deterministically inherit explicit conversational context

## Conversational Architecture

The Phase 4A stack is intentionally layered:

`Chat UI -> Conversation State -> Context Resolution -> Engineering Query Adapter -> Existing Governed Retrieval -> Existing Grounded Engineering Answer -> Chat Response Adapter`

This keeps the governed backend structured and deterministic while allowing the UI layer to behave conversationally.

## Data Models

New package: `src/research_chat/`

Core models:

- `ResearchConversation`
- `ResearchChatMessage`
- `ConversationContext`
- `ContextResolutionRecord`

Phase 4A stores these objects in Streamlit session state only. Diagnostic serialization is supported, but disk is not the canonical source of truth for the active chat.

## Identifier Behavior

- every new conversation receives a fresh `conversation_id`
- every new message receives a fresh `message_id`
- conversation and message IDs remain stable after creation
- message IDs remain stable through serialization and deserialization
- IDs are generated with UUID-backed runtime uniqueness rather than content hashing, so identical text does not reuse identifiers

## State Handling

Governed chat state lives under `st.session_state["governed_state"]` and now includes:

- `conversation`
- `form_inputs`
- latest backend artifacts for the most recent turn
- existing mode-local error and diagnostics slots

Mode switching still preserves:

- Legacy MKG Search state
- Governed Engineering Assistant state
- Human Review Workbench state

Switching away from governed mode does not destroy the in-memory conversation.

## Context Inheritance

Context resolution is deterministic and explicit.

Stored conversational context can preserve:

- current subject
- material
- operating condition
- known inputs
- requested task
- previous engineering query metadata
- selected candidate IDs
- previous answer outcome

Follow-up detection is intentionally conservative. It inherits context only when an active subject already exists and the new turn looks like a follow-up reference such as:

- `What inputs does it require?`
- `What information is still missing?`
- `Show the source evidence.`

Each resolved value produces a `ContextResolutionRecord` that captures:

- resolved value
- source message ID
- source kind
- resolution method
- deterministic confidence label

## Conversational Context vs Scientific Evidence

Phase 4A maintains a hard distinction between:

- conversational context used to understand referents
- retrieved engineering evidence used to support claims

Inherited context helps determine what the user means. It is not inserted as scientific evidence, does not change provenance, and does not promote pending knowledge into an authoritative answer.

## Query Adaptation

`build_engineering_query_from_chat(...)` combines:

- the raw user message
- inherited conversational context when appropriate
- explicit advanced-context fields

Important behavior:

- raw user text is preserved exactly
- contextualized follow-up text is stored separately as `contextualized_question_override`
- explicit advanced-context values override inherited context only when non-blank
- blank advanced fields do not erase inherited context

The resulting adapted form state is then passed into the existing governed query execution path.

## Answer Rendering

Assistant messages now render as normal chat turns first, then expose structured details through expanders.

Structured panels include:

- equation and variables
- required or missing information
- implementation guidance
- evidence and provenance
- applicability
- governance
- traceability
- developer diagnostics

This preserves the governed artifacts without surfacing raw backend payloads as the primary chat experience.

## Abstention Behavior

When the backend returns `NO_APPROVED_KNOWLEDGE`, the assistant renders a governed abstention in conversational language.

The UI explicitly preserves the difference between:

- approved governed knowledge
- pending informational knowledge
- rejected or unavailable knowledge

There is no automatic fallback to Legacy MKG.

## Follow-Up Handling

Follow-up suggestions are deterministic and derived from the governed answer and retrieval state.

They are not LLM-generated.

Typical suggestions include:

- `What inputs are required?`
- `What information is still missing?`
- `What assumptions does this model make?`
- `When should this equation not be used?`
- `Show the source evidence.`

## Advanced Engineering Context

The old governed form fields remain available behind `Advanced engineering context`.

Retained controls:

- material
- operating temperature or condition
- known inputs
- requested task type
- implementation guidance toggle
- model comparison toggle
- maximum models
- pending informational knowledge toggle
- pending candidate count
- pending-status filter

Researchers can now ask ordinary questions without filling these fields first.

## Relationship To Existing Governed Backend

Phase 4A deliberately preserves:

- governed graph loading
- approved candidate eligibility rules
- engineering retrieval
- support-bundle generation
- grounded engineering answer generation
- pending transparency behavior
- Human Review Workbench behavior
- Legacy MKG behavior

The main backend change is the addition of a chat-turn adapter that preserves raw user input while separately constructing contextualized retrieval text.

## Output Artifacts

Existing Phase 3 output roots remain unchanged.

Optional chat diagnostics are written under:

- `outputs/research_chat/diagnostics/`

These are for inspection only and are not the canonical conversation store.

## Tests

Added focused Phase 4A coverage for:

- unique conversation IDs
- stable conversation IDs
- unique message IDs
- stable message IDs after serialization
- message serialization and deserialization
- empty new conversation behavior
- follow-up subject inheritance
- material inheritance
- operating-condition inheritance
- raw user message preservation
- explicit advanced-context override behavior
- blank advanced-field non-erasure
- no unsupported inference when no active subject exists
- governed chat abstention rendering
- new-chat context isolation

Existing Streamlit Phase 3 tests continue to validate:

- mode separation
- governed query execution
- legacy flow preservation
- empty-graph abstention
- pending candidate transparency
- rendering helpers

## Runtime Verification

Phase 4A verification should include:

- unit and integration tests
- a fresh Streamlit process started from the current working tree
- live navigation across all three modes
- sequential governed chat turns
- follow-up context preservation
- New Chat isolation
- governed abstention display
- absence of runtime import errors or tracebacks

## Limitations

Phase 4A still has intentional limits:

- no persistent conversations
- no simultaneous-user isolation
- no uploaded paper support
- no corpus-specific chat attachments
- no external search
- no LLM synthesis
- no database-backed session storage

## Next Steps Toward Phase 4B

Recommended next architectural step:

1. Introduce persistent conversation storage without changing the `ResearchConversation` and `ResearchChatMessage` contracts.
2. Add a conversation index for multiple chat threads while keeping the current per-thread context model.
3. Preserve the current separation between conversational context and governed evidence when paper uploads or hybrid retrieval are added later.
4. Treat optional future LLM synthesis as a separate response layer, not as a replacement for governed retrieval or provenance tracking.
