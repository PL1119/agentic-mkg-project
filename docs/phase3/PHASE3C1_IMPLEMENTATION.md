# Phase 3C1 Implementation

Phase 3C1 adds an isolated `src/engineering_implementer/` package that transforms a governed retrieval result into a grounded, non-authoritative `EngineeringImplementationProposal`. The Implementer consumes the existing `EngineeringQuery`, `EngineeringRetrievalResult`, and `EngineeringSupportBundle` contracts and does not change legacy retrieval, legacy grounded-answer behavior, or the governed Streamlit path.

## Architecture

The package is intentionally split into deterministic stages:

- `request_models.py`: request contract and deterministic request IDs.
- `intent_analysis.py`: explicit classification of prediction, calculation, simulation, implementation, measurement, comparison, applicability, missing-input, and explanation intents.
- `model_selection.py`: approved-model gating and measurement-versus-prediction safeguards.
- `implementation_planning.py`: proposal assembly, missing-input analysis, variable mapping, ordered steps, warnings, and abstention behavior.
- `prompt_builder.py` and `parser.py`: manual Codex packet/prompt orchestration and strict JSON parsing for future live-LLM compatibility.
- `implementer.py`: deterministic offline pathway plus isolated real and synthetic evaluation-suite generation.

This differs from the Phase 3B2 grounded-answer builder in one key way: B2 explains retrieved knowledge conservatively, while C1 tries to explain how an engineer would use a selected governed model without executing it. The output remains non-executable and non-authoritative.

## Input And Output Contracts

Input source:

- natural-language user request
- parsed governed `engineering_query`
- retrieval result ID and path
- approved support bundles from the governed retrieval output
- provenance, verification, governance, warnings, and limitations already attached to those bundles

Primary output:

- `EngineeringImplementationProposal`
- exact preserved equation when supported
- selected and alternative model IDs
- interpreted intent
- required inputs, known supplied inputs, and missing required inputs
- supported variables, parameters, applicability, validity, invalidity, warnings, limitations, evidence, and provenance
- ordered implementation steps
- validation checks
- questions for the user
- `executable: false`
- `authoritative: false`
- deterministic signature

The package also creates:

- deterministic implementer requests
- deterministic input packets
- strict manual-orchestration prompts
- schema-validated proposal JSON
- review markdown
- run diagnostics

## Grounding And Safeguards

Grounding is enforced in three places:

1. The input packet includes only governed support bundles and explicit instructions not to use outside knowledge.
2. Model selection refuses to bypass real governed emptiness and returns `NO_APPROVED_MODEL` when the current real graph has zero approved active models.
3. Measurement requests are checked separately so predictive equations are not presented as experimental measurement methods unless such a procedure is explicitly supported.

Inference handling is explicit. When the proposal includes planning guidance inferred from the presence of a supported equation or the absence of user-supplied inputs, the statement includes rationale, evidence IDs, confidence, and a warning that verification is still required.

## Real And Synthetic Evaluation

Real governed mode:

- uses the current real governed retrieval fixtures
- preserves honest abstention
- returns `NO_APPROVED_MODEL`
- does not fall back to legacy retrieval, repaired candidates, or synthetic records

Synthetic evaluation mode:

- uses isolated synthetic retrieval fixtures already present under `outputs/engineering_graph_retrieval/results/`
- labels outputs as `SYNTHETIC_EVALUATION_ONLY`
- demonstrates variable mapping, missing-input detection, alternative-model comparison, implementation-step generation, and measurement-versus-prediction separation

The evaluation suite writes only to `outputs/engineering_implementer/` and leaves protected legacy retrieval and answer artifacts unchanged.

## Manual Codex Orchestration

The package supports manual Codex orchestration now and can later support a live LLM client without redesign:

- `prompts/engineering_implementer/implementer_system_prompt.md`
- `prompts/engineering_implementer/implementer_task_prompt.md`
- `schemas/engineering_implementer/*.schema.json`
- parser and validator for strict JSON-only responses
- deterministic offline builder in `implementer.py`

## Limitations

- No live implementation-verifier exists yet.
- No solver execution is allowed.
- No unit conversion is performed unless future support is explicitly grounded.
- Real governed mode still abstains because there are no Controller-approved active real engineering models as of July 24, 2026.
- Synthetic-mode examples are evaluation-only and must not leak into normal Streamlit governed mode.

## Rollback

To roll back Phase 3C1, remove only the isolated additions:

- `src/engineering_implementer/`
- `schemas/engineering_implementer/`
- `prompts/engineering_implementer/`
- `tests/engineering_implementer/`
- `outputs/engineering_implementer/`
- the single Phase 3C1 link added to `docs/phase3/README.md`

## Scope And Protections

- No legacy retrieval code changed.
- No legacy grounded-answer code changed.
- No governed Streamlit routing changed.
- No real record was approved or promoted.
- No production graph version was created.
- No commit or push was performed.
