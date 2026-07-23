# Phase 3B2 Implementation

## Objective

Phase 3B2 adds a reusable, read-only grounded engineering answer layer that consumes the governed Phase 3B1 `EngineeringRetrievalResult` contract and turns it into a stable answer artifact for future UI and agent use.

## Relationship To The Final Platform

The PI's final platform needs an answer layer that does more than surface an equation. It must explain what a model predicts, why it is relevant, whether it is applicable, what is still missing, what evidence supports the answer, and what governance or verification limits remain. Phase 3B2 implements that answer layer in parallel with the existing Phase 2C path so it can be evaluated safely before any integration.

## Legacy Grounded Scientific Answer Baseline

Current legacy answer generation lives in `src/grounded_answer.py` and is exercised by `tests/test_grounded_answer.py`.

Current design:

- input retrieval artifact:
  - legacy `retrieve_graph_matches(...)` result from `src/graph_retrieval.py`
- context assembly:
  - collects retrieved equation/model nodes from `matches` and `subgraph`
  - collects exact retrieved supporting edges from the returned subgraph
  - collects nearby variable-like nodes linked by those edges
- claim generation:
  - deterministic `direct_answer`
  - `relevant_equations`
  - `variables`
  - `supporting_graph_facts`
  - `evidence`
  - `provenance`
- citation and grounding protections:
  - every equation must map to a retrieved equation/model node
  - every supporting graph fact must exactly match a retrieved edge
  - provenance fields must match retrieved node metadata
  - answer query must exactly equal `retrieval_result.query`
- output schema:
  - `schemas/answer.schema.json`
- artifact location:
  - `outputs/answers/`
- Streamlit relation:
  - `app/streamlit_app.py` currently uses the legacy retrieval and legacy grounded answer path

Concepts reused by Phase 3B2:

- deterministic answer assembly
- strict grounding validation
- persisted answer artifacts
- read-only comparison with prior behavior

Legacy limitations not reused directly:

- no engineering governance awareness
- no verification visibility
- no applicability reasoning beyond retrieved structure
- no explicit missing-information analysis
- no implementation-plan contract
- no support-bundle contract shaped for future engineering agents

## Phase 3B2 Package

Implemented package:

- `src/grounded_engineering_answer/`

Key modules:

- `request_models.py`
- `answer_models.py`
- `bundle_selection.py`
- `claim_grounding.py`
- `applicability_summary.py`
- `missing_information.py`
- `implementation_plan.py`
- `answer_builder.py`
- `validation.py`
- `serialization.py`
- `comparison.py`
- `diagnostics.py`

Supporting assets:

- `prompts/grounded_engineering_answer/`
- `schemas/grounded_engineering_answer/`
- `tests/grounded_engineering_answer/`
- `outputs/grounded_engineering_answer/`

## Request Contract

Implemented request model:

- `EngineeringAnswerRequest`

Fields:

- `request_id`
- `original_user_query`
- `engineering_query`
- `retrieval_result_id`
- `retrieval_result_path`
- `retrieval_result`
- `requested_answer_type`
- `requested_detail_level`
- `implementation_requested`
- `comparison_requested`
- `evidence_requirement`
- `maximum_models_to_discuss`
- `allow_pending_information_display`
- `execution_mode`
- `schema_version`

Supported answer types:

- `model_recommendation`
- `equation_explanation`
- `applicability_assessment`
- `implementation_guidance`
- `missing_input_analysis`
- `model_comparison`
- `engineering_answer`

Supported execution modes:

- `REAL_GOVERNED`
- `SYNTHETIC_EVALUATION`

Synthetic mode is labeled in:

- answer outcomes
- warnings
- Markdown rendering
- synthetic output directory placement

## Answer Outcomes

Implemented explicit outcomes:

- `ANSWER_AVAILABLE`
- `PARTIAL_ANSWER`
- `MORE_INFORMATION_REQUIRED`
- `NO_APPROVED_KNOWLEDGE`
- `NO_APPLICABLE_MODEL`
- `SYNTHETIC_EVALUATION_ONLY`

Current decision behavior in `src/grounded_engineering_answer/answer_builder.py`:

- real mode with zero eligible governed candidates returns `NO_APPROVED_KNOWLEDGE`
- selected model plus blocking missing inputs returns `MORE_INFORMATION_REQUIRED`
- selected model plus non-blocking missing inputs returns `PARTIAL_ANSWER`
- no selected model after governed selection returns `NO_APPLICABLE_MODEL`
- synthetic mode returns `SYNTHETIC_EVALUATION_ONLY`

## GroundedClaim Contract

Implemented in:

- `src/grounded_engineering_answer/answer_models.py`
- `src/grounded_engineering_answer/claim_grounding.py`

Each material engineering statement is represented by a `GroundedClaim` carrying:

- claim identity
- normalized subject-predicate-object slots
- support level
- bundle, evidence, graph, paper, page, section, and chunk references
- verification and governance status
- direct vs inferred flag
- confidence
- limitations and warnings

Supported claim types include:

- equation identity
- prediction target
- relevance
- physical meaning
- required input
- output
- variable definition
- parameter definition
- unit
- assumption
- material applicability
- validity condition
- invalidity condition
- implementation step
- numerical consideration
- alternative model
- missing information
- limitation
- recommendation

## Bundle Selection And Recommendation Policy

Selection is deterministic and implemented in:

- `src/grounded_engineering_answer/bundle_selection.py`

Current policy:

- rejected, contradicted, or clearly ineligible candidates are not recommended
- real mode does not select synthetic-only knowledge
- explicit incompatibility prevents recommendation
- insufficient evidence yields conservative recommendation states
- lower-ranked but applicable candidates can outrank higher-ranked incompatible candidates
- very low-signal out-of-domain bundles are suppressed instead of being upgraded into recommendations

Recommendation states:

- `RECOMMENDED`
- `POTENTIALLY_SUITABLE`
- `NOT_RECOMMENDED`
- `INSUFFICIENT_INFORMATION`
- `ALTERNATIVE`
- `NO_SELECTION`

The answer layer does not recommend a model from lexical ranking alone.

## Applicability Summary

Implemented in:

- `src/grounded_engineering_answer/applicability_summary.py`

The summary preserves conservative status for:

- overall applicability
- material assessment
- regime assessment
- operating-condition assessment
- assumption assessment
- validity and invalidity conditions
- calibration or input completeness concerns
- warnings and disqualifying conditions

Absence of evidence is preserved as insufficient information rather than treated as proof of validity.

## Missing-Information Analysis

Implemented in:

- `src/grounded_engineering_answer/missing_information.py`

Each missing item records:

- missing name
- why it is required
- source model
- graph or bundle basis
- whether it blocks use
- whether the user can supply it
- whether external literature or experiment would be required
- suggested follow-up question

No default values are invented.

## Implementation Plan Contract

Implemented in:

- `src/grounded_engineering_answer/implementation_plan.py`

`EngineeringImplementationPlan` is deliberately non-executable and includes:

- selected model identity
- required inputs and units
- assumptions
- initial and boundary conditions
- ordered grounded steps
- intermediate quantities
- expected outputs
- calibration steps
- numerical considerations
- validation and failure checks
- missing prerequisites
- evidence and provenance
- verification and governance summaries
- `executable: false`

The plan does not execute solvers, select arbitrary methods, invent tolerances, or claim that a numerical prediction was computed.

## Final Answer Contract

Implemented in:

- `src/grounded_engineering_answer/answer_models.py`

`GroundedEngineeringAnswer` includes:

- answer identity and request linkage
- original user query
- governed answer outcome
- human summary
- selected and alternative models
- equation, purpose, physical meaning, and predicted quantity
- applicability summary
- required and known inputs
- missing information
- variables, parameters, and units
- assumptions
- initial and boundary conditions
- validity and invalidity conditions
- implementation plan
- numerical cautions
- limitations and warnings
- grounded claims
- evidence and provenance
- verification and governance summaries
- graph version and retrieval result ID
- support bundle IDs and traceability
- synthetic evaluation flag
- deterministic run signature
- creation time and schema version

## Claim-Grounding Validation

Implemented in:

- `src/grounded_engineering_answer/validation.py`
- `src/grounded_engineering_answer/claim_grounding.py`

Current safeguards reject or flag:

- claims without bundle support
- missing evidence IDs
- graph IDs absent from the source bundle
- paper, page, or section claims unsupported by provenance
- unsupported claim-strength upgrades
- unsupported unit, applicability, and implementation assertions

This keeps the answer layer from laundering support through a bundle identifier alone.

## Real Empty-Graph Behavior

Observed on Thursday, July 23, 2026:

- current governed real graph accepted `EquationModel` availability for B1 retrieval remains effectively empty for answer generation
- all 12 real evaluation requests returned `NO_APPROVED_KNOWLEDGE`
- no synthetic fallback was used
- no legacy fallback was used to fill in governed-answer content

This is the expected honest real-mode behavior at the current governance state.

## Synthetic Evaluation

Synthetic evaluation uses the isolated Phase 3B1 synthetic retrieval outputs and writes artifacts under:

- `outputs/grounded_engineering_answer/synthetic_evaluation/`

Observed on Thursday, July 23, 2026:

- 12 synthetic requests
- 12 synthetic answers
- 10 selected models
- 25 missing-information items
- 4 blocking missing-input findings
- 1 non-executable implementation plan
- 34 grounded claims
- 24 directly supported claims
- 10 inferred claims

Synthetic outputs are prominently labeled:

- `SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE`

Covered scenarios:

- pressure model
- heat-source model
- required-input request
- material applicability
- operating-condition applicability
- implementation guidance
- missing-input scenario
- invalidity request
- model comparison
- incompatible material
- out-of-domain query
- insufficient-information query

## Legacy Comparison

Implemented in:

- `src/grounded_engineering_answer/comparison.py`

The comparison harness is read-only and compares:

- legacy answer status
- engineering governed outcome
- equation visibility
- selected-model visibility
- missing-input visibility
- provenance visibility
- verification visibility
- governance visibility
- answer length
- deterministic repeatability flag

The harness does not mutate legacy retrieval outputs or legacy answer artifacts.

## Manual Codex Prompt Workflow

Added prompts:

- `prompts/grounded_engineering_answer/answer_system_prompt.md`
- `prompts/grounded_engineering_answer/answer_task_prompt.md`

Prompt guardrails require:

- only supplied retrieval bundles
- no outside knowledge
- no invented values
- explicit missing-information reporting
- provenance preservation
- conservative recommendation
- structured JSON only
- non-executable implementation guidance
- no promotion of pending or synthetic knowledge into real-mode answers

The deterministic builder remains usable without live LLM execution.

## Read-Only API

Exposed through `src/grounded_engineering_answer/__init__.py`:

- `build_engineering_answer_request(...)`
- `select_engineering_support_bundles(...)`
- `analyze_missing_information(...)`
- `build_engineering_implementation_plan(...)`
- `build_grounded_engineering_answer(...)`
- `validate_grounded_claims(...)`
- `render_grounded_engineering_answer_markdown(...)`
- `compare_with_legacy_answer(...)`
- `load_grounded_engineering_answer(...)`
- `run_phase3b2_evaluation_suite(...)`

No API method writes to the engineering graph, mutates retrieval results, or changes prior phase artifacts.

## Diagnostics And Review Reports

Generated under:

- `outputs/grounded_engineering_answer/diagnostics/`
- `outputs/grounded_engineering_answer/review_reports/`
- `outputs/grounded_engineering_answer/synthetic_evaluation/`

Diagnostics summarize:

- request and answer counts
- outcome distribution
- recommendations and abstentions
- missing-information counts
- implementation-plan count
- grounded-claim counts by support level
- evidence, provenance, traceability, verification, and governance visibility
- legacy-comparison coverage

Per-request review reports now include:

- question
- retrieval result ID
- answer outcome
- selected model and rationale
- equation
- applicability
- required inputs
- missing information
- implementation plan presence and steps
- invalidity conditions
- limitations and warnings
- evidence excerpts
- provenance summary
- verification and governance status
- grounded-claim audit summary
- legacy comparison
- human-review flag

## Tests

Primary Phase 3B2 suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\grounded_engineering_answer -p "test_*.py"
```

Result on Thursday, July 23, 2026:

- `Ran 32 tests in 4.131s`
- `OK (skipped=1)`

Additional regression suites rerun after Phase 3B2 implementation:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_graph_retrieval -p "test_*.py"
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge_graph -p "test_*.py"
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge_controller -p "test_*.py"
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge_verifier -p "test_*.py"
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge_builder -p "test_*.py"
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge -p "test_*.py"
.\.venv\Scripts\python.exe -m unittest tests.test_graph_retrieval tests.test_grounded_answer tests.test_prepare_codex_packets tests.test_extractor_agent tests.test_codex_pipeline tests.test_streamlit_app
```

Results:

- `tests/engineering_graph_retrieval`: `Ran 31 tests` -> `OK`
- `tests/engineering_knowledge_graph`: `Ran 24 tests` -> `OK`
- `tests/engineering_knowledge_controller`: `Ran 12 tests` -> `OK`
- `tests/engineering_knowledge_verifier`: `Ran 31 tests` -> `OK`
- `tests/engineering_knowledge_builder`: `Ran 22 tests` -> `OK`
- `tests/engineering_knowledge`: `Ran 32 tests` -> `OK`
- legacy and Streamlit regression group: `Ran 42 tests` -> `OK`

## Protected Scope Verification

Protected pre-existing files remained unchanged:

- `src/graph_retrieval.py`
- `src/grounded_answer.py`
- `src/graph_builder.py`
- `src/tree_graph_builder.py`
- `src/prepare_codex_packets.py`
- `app/streamlit_app.py`

Protected pre-existing artifact trees also remained unchanged across Phase 3B2 validation:

- `outputs/retrieval/`
- `outputs/answers/`
- `outputs/codex_synthesized/graphs/`
- `outputs/codex_synthesized/synthesized_mkg.json`
- `outputs/engineering_knowledge_prototype/`
- `outputs/engineering_knowledge_builder_prototype/`
- `outputs/engineering_knowledge_verifier_prototype/`
- `outputs/engineering_knowledge_controller_prototype/`
- `outputs/engineering_knowledge_graph/`
- `outputs/engineering_graph_retrieval/`

Phase 3B2 writes only to:

- `src/grounded_engineering_answer/`
- `prompts/grounded_engineering_answer/`
- `schemas/grounded_engineering_answer/`
- `tests/grounded_engineering_answer/`
- `outputs/grounded_engineering_answer/`
- `docs/phase3/PHASE3B2_IMPLEMENTATION.md`
- `docs/phase3/README.md`

## Criteria Before Streamlit Integration

Before replacing the legacy answer layer or wiring this into the user-facing app:

- real governed engineering graph must contain approved active models
- PI must review the support-bundle and grounded-answer contracts
- recommendation thresholds should be reviewed against real accepted knowledge
- UI policy must be defined for abstentions, pending informational leads, and synthetic labels
- answer rendering must be tested against future Implementer Agent consumers

## Limitations And Deferred Work

Current limitations:

- real governed answer mode honestly abstains because approved real engineering model availability is still empty
- recommendation logic is deterministic and ruled, not learned
- no vector retrieval or live external search is used
- no automatic unit conversion is performed
- no numerical solver execution is attempted
- no code-generation or simulation execution is attempted

Deferred executable-Implementer work:

- agent-facing execution planning
- solver integration
- material-property acquisition
- governed write-back from validated downstream use
- future Streamlit integration

## Rollback

Phase 3B2 can be rolled back by deleting only:

- `src/grounded_engineering_answer/`
- `prompts/grounded_engineering_answer/`
- `schemas/grounded_engineering_answer/`
- `tests/grounded_engineering_answer/`
- `outputs/grounded_engineering_answer/`
- `docs/phase3/PHASE3B2_IMPLEMENTATION.md`

Then remove the Phase 3B2 link from `docs/phase3/README.md`.
