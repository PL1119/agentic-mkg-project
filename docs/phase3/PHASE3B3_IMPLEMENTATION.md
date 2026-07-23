# Phase 3B3 Implementation

## Objective

Phase 3B3 integrates the Phase 3B1 governed engineering retrieval path and the Phase 3B2 grounded engineering answer path into Streamlit behind an explicit dual-mode UI without removing or silently altering the legacy MKG experience.

## Relationship To The Final User-Facing Platform

This is the first milestone that exposes the governed engineering path to an end user. It is designed so the governed mode can eventually become the main scientific engineering interface through policy and configuration changes rather than a UI rewrite.

## Streamlit Architecture Before And After

Before Phase 3B3:

- one Streamlit file: `app/streamlit_app.py`
- one visible mode
- legacy query text input and top-k slider
- legacy execution path only:
  - `src/graph_retrieval.py`
  - `src/grounded_answer.py`
- legacy output folders only:
  - `outputs/retrieval/`
  - `outputs/answers/`

After Phase 3B3:

- `app/streamlit_app.py` remains the entry point
- new governed orchestration module:
  - `app/streamlit_engineering.py`
- new pure UI helper modules:
  - `app/streamlit_components/`
- explicit mode selector with persistent session state
- preserved legacy path
- new governed path:
  - read-only graph load
  - Phase 3B1 retrieval
  - Phase 3B2 answer generation
  - governed answer rendering
- governed Streamlit artifact roots isolated under:
  - `outputs/engineering_graph_retrieval/streamlit_sessions/`
  - `outputs/grounded_engineering_answer/streamlit_sessions/`

## Legacy Versus Governed Mode

### Legacy MKG

- label: `Legacy MKG Search`
- identifier: `LEGACY_MKG`
- description: searches the synthesized flat MKG using the existing TF-IDF retrieval path
- behavior:
  - calls `retrieve_graph_matches(...)`
  - calls `generate_and_write_grounded_answer(...)`
  - preserves existing `run_search(...)` behavior and output folders

### Governed Engineering

- label: `Governed Engineering Assistant`
- identifier: `GOVERNED_ENGINEERING`
- description: uses Controller-approved engineering knowledge, applicability-aware graph retrieval, and grounded engineering answers
- behavior:
  - never silently falls back to legacy
  - reads the governed engineering graph only
  - uses Phase 3B1 and Phase 3B2 packages
  - writes isolated governed UI artifacts only

## Mode-Selection Behavior

Implemented in:

- `app/streamlit_components/mode_selector.py`
- `app/streamlit_engineering.py`
- `app/streamlit_app.py`

Current behavior:

- default mode is `LEGACY_MKG`
- the active mode is stored in session state
- legacy and governed state buckets are kept separate
- switching modes preserves prior results from the other mode

## Governed Query Form

The governed form captures:

- natural-language engineering question
- optional material
- optional operating temperature or condition
- optional known inputs
- requested task type
- implementation-guidance checkbox
- comparison checkbox
- maximum models
- show-pending-knowledge checkbox

The original user language remains primary. Structured fields enrich the retrieval query and the answer request without overwriting the original question stored in the final answer.

## Execution Flow

### Legacy Path

`app/streamlit_app.py` still uses the existing:

- `retrieve_graph_matches(...)`
- `generate_and_write_grounded_answer(...)`
- `write_retrieval_outputs(...)`

No governed package is invoked when legacy mode is selected.

### Governed Path

Implemented in `app/streamlit_engineering.py`:

1. load the current engineering graph read-only with `load_current_engineering_graph(...)`
2. build an enriched engineering query text from the form
3. run `retrieve_engineering_knowledge(...)` in `ENGINEERING_HYBRID_RULED`
4. build a Phase 3B2 answer request while preserving the original user query
5. run `build_grounded_engineering_answer(...)`
6. optionally generate read-only comparison artifacts
7. write isolated Streamlit session artifacts
8. render the governed answer in Streamlit

## Empty Governed Graph Behavior

The current real governed graph is still in an honest abstention state.

Current UI behavior when the governed graph has zero accepted active `EquationModel` nodes:

- displays a normal informational panel, not an error
- states:
  - `No Controller-approved engineering models are currently available.`
- shows:
  - governed graph version
  - accepted model count
  - pending count
- explains:
  - pending or held knowledge is not treated as approved answer content
  - no synthetic fallback is used
  - no silent legacy fallback is used

## Answer Rendering

Governed answer rendering is split between:

- `app/streamlit_components/engineering_answer_view.py`
- `app/streamlit_components/status_view.py`
- `app/streamlit_components/provenance_view.py`
- `app/streamlit_app.py`

Sections are rendered only when data exists, including:

- answer summary
- recommended model
- equation
- predicted quantity
- relevance
- applicability
- required inputs
- known inputs
- missing information
- implementation guidance
- assumptions
- initial and boundary conditions
- validity and invalidity conditions
- numerical cautions
- alternatives
- limitations
- evidence and provenance
- verification status
- governance status
- traceability

Detailed evidence, provenance, and diagnostics are kept in expanders so the default view stays readable.

## Comparison Rendering

Implemented in:

- `app/streamlit_components/support_bundle_view.py`

When comparison is requested and multiple candidates exist, Streamlit renders a comparison table showing:

- model name
- total retrieval score
- recommendation state
- applicability
- material match
- missing-input count
- implementation availability
- verification status
- governance status
- key limitations

The UI explicitly warns that the highest retrieval score is not automatically the best model.

## Missing-Information Handling

Missing information is surfaced prominently in governed mode. Each item shows:

- what is missing
- why it is required
- whether it blocks use
- whether the user can provide it
- a suggested follow-up question

No values are invented automatically.

## Evidence And Provenance View

Implemented in:

- `app/streamlit_components/provenance_view.py`

The evidence view surfaces:

- source paper
- page
- section
- chunk
- evidence text
- evidence ID
- verification status
- governance status

Internal identifiers are pushed into an advanced expander rather than the default summary.

## Session-State Design

Implemented in:

- `app/streamlit_engineering.py`

State is isolated by mode:

- `legacy_state`
- `governed_state`

Each stores:

- latest query
- latest retrieval result
- latest answer
- selected model
- form inputs
- artifact paths
- error state
- developer diagnostics

Switching modes does not destroy results from the other mode.

## Error Handling

Governed execution wraps the following safely:

- missing or malformed graph snapshot
- retrieval failure
- answer validation failure
- disabled synthetic access
- empty governed graph

User-facing errors are concise and actionable. Detailed technical information is only shown in a collapsed debug section.

## Developer Diagnostics

Governed mode includes a hidden-by-default diagnostics expander showing:

- active mode
- graph version
- retrieval mode
- result ID
- answer ID
- candidate count
- support-bundle count
- deterministic signature
- timing
- output paths

## Output Artifacts

Legacy mode continues to write:

- `outputs/retrieval/`
- `outputs/answers/`

Governed Streamlit mode writes to isolated UI session folders:

- `outputs/engineering_graph_retrieval/streamlit_sessions/queries/`
- `outputs/engineering_graph_retrieval/streamlit_sessions/results/`
- `outputs/grounded_engineering_answer/streamlit_sessions/requests/`
- `outputs/grounded_engineering_answer/streamlit_sessions/answers/`
- `outputs/grounded_engineering_answer/streamlit_sessions/review_reports/`
- `outputs/grounded_engineering_answer/streamlit_sessions/comparisons/`

During automated validation, temporary output roots were used so existing governed artifacts remained unchanged.

## Tests

New Phase 3B3 tests:

- `tests/streamlit_phase3/test_mode_selection.py`
- `tests/streamlit_phase3/test_session_state.py`
- `tests/streamlit_phase3/test_governed_empty_graph.py`
- `tests/streamlit_phase3/test_governed_query_flow.py`
- `tests/streamlit_phase3/test_legacy_flow_unchanged.py`
- `tests/streamlit_phase3/test_no_synthetic_leakage.py`
- `tests/streamlit_phase3/test_rendering.py`
- `tests/streamlit_phase3/test_error_handling.py`

Primary B3 command:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\streamlit_phase3 -p "test_*.py"
```

Result on Thursday, July 23, 2026:

- `Ran 18 tests`
- `OK`

Additional required regressions were rerun after implementation.

## Limitations

- the real governed graph still has no approved active engineering model for real answers
- governed mode therefore demonstrates honest abstention in real mode
- synthetic governed UI behavior is test-only and gated by an explicit developer flag
- governed answer rendering is functional but still intentionally conservative and data-dense

## Criteria For Making Governed Mode The Default

Before defaulting to governed mode:

- the governed graph must contain approved active engineering models
- the PI must approve abstention and pending-knowledge display policy
- governed answers must be reviewed for usefulness on real accepted knowledge
- the Streamlit team should confirm the governed answer contract is stable enough for long-term support

## Criteria For Deprecating Legacy Mode

Legacy mode should not be deprecated until:

- governed mode covers the core legacy use cases acceptably
- approved governed graph coverage exists for user-facing engineering questions
- the PI accepts the governance-first abstention behavior as the main user experience
- stakeholders agree that the legacy TF-IDF path is no longer needed for fallback exploration

## Rollback

Phase 3B3 can be rolled back by deleting only:

- `app/streamlit_engineering.py`
- `app/streamlit_components/`
- `tests/streamlit_phase3/`
- `docs/phase3/PHASE3B3_IMPLEMENTATION.md`

Then restore the prior version of `app/streamlit_app.py` and remove the Phase 3B3 link from `docs/phase3/README.md`.
