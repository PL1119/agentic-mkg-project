# Phase 3C2 Implementation

Phase 3C2 adds an isolated `src/engineering_implementation_verifier/` package that reviews a stored Phase 3C1 `EngineeringImplementationProposal` against its matching governed retrieval result, support bundle, optional grounded engineering answer, and graph-linked evidence. The Engineering Implementation Verifier does not approve, promote, execute, or write graph knowledge, and it is not integrated into Streamlit yet.

## Role And Architecture

This verifier is intentionally different from the earlier engineering-knowledge verifier:

- the Phase 3A3 knowledge verifier evaluates whether extracted engineering knowledge records are supported enough to enter governed graph consideration;
- the Phase 3C2 implementation verifier evaluates whether a specific proposed use of a governed model is suitable, complete, traceable, and scientifically defensible for a particular user request.

The package is split into deterministic layers:

- `input_packets.py`: loads the stored C1 proposal, matching C1 request, B1 retrieval result, optional B2 answer, support bundle, and graph-linked references into a packet.
- `checks.py`: deterministic scientific checks for equation identity, output quantity, variable definitions, units, dimensional support, applicability, missing inputs, implementation steps, evidence, provenance, and validation planning.
- `verifier.py`: combines those checks into a typed `EngineeringImplementationVerificationResult`.
- `revision_requests.py`: emits separate revision-request artifacts without modifying the original proposal.
- `workflow.py`: runs the isolated real and synthetic pilot and writes outputs only under `outputs/engineering_implementation_verifier/`.
- `diagnostics.py`: generates summaries plus protected-file checksum comparisons.

## Input Contract

Each verification packet contains:

- the full Phase 3C1 implementation proposal;
- the stored C1 request artifact;
- the matching Phase 3B1 retrieval result;
- the matching governed support bundle set;
- the selected support bundle;
- the matching Phase 3B2 grounded engineering answer when available;
- the governed EquationModel node when available through the selected support bundle graph nodes;
- graph nodes, graph edges, provenance, governance, verification metadata, evidence references, graph references, traceability, known inputs, missing inputs, limitations, and warnings.

This preserves traceability across:

user request -> retrieval result -> support bundle -> graph-linked node/evidence -> implementation proposal -> implementation verification result

## Output Contracts

Primary output:

- `EngineeringImplementationVerificationResult`
- conservative overall verification status
- suitability status
- implementation-readiness status
- category-level statuses for equation identity, output quantity, variable definitions, units, dimensional support, applicability, inputs, assumptions, boundary conditions, numerical method, implementation steps, evidence, provenance, and validation plan
- supported claims
- supported-with-limitations claims
- unsupported claims
- contradicted claims
- insufficient-information claims
- blocking issues
- nonblocking warnings
- missing information
- requested revisions
- required user follow-up
- evidence and graph references
- traceability
- `authoritative: false`
- `executable: false`

Secondary output:

- `EngineeringImplementationRevisionRequest`
- separate blocking issues
- fields requiring revision
- evidence or user information required
- follow-up questions
- prohibited unsupported changes
- verifier rationale
- `authoritative: false`

## Verification Dimensions Implemented

The deterministic checks cover:

- equation identity and transcription consistency
- selected-model and support-bundle identity alignment
- requested-output versus predicted-output compatibility
- measurement-versus-prediction distinction
- variable and parameter definition completeness and duplication
- available unit metadata and limited dimensional support checks
- material, regime, and operating-condition applicability
- missing required inputs
- assumptions and boundary-condition availability
- implementation-step ordering and unsupported default-value language
- numerical-method evidence availability
- evidence ID completeness
- provenance completeness
- validation-plan presence
- synthetic-to-real leakage
- authoritative or executable flag violations

## Suitability And Readiness Policy

Conservative policy in this prototype:

- `INSUFFICIENT_EVIDENCE` is used when real governed mode still has no Controller-approved active model to verify.
- `NOT_SUITABLE` is used when the proposed output quantity or scenario fit is wrong for the user request.
- `REVISION_REQUIRED` is used when the model may be relevant but important blocking issues remain, such as missing required inputs or incomplete verification support.
- `MORE_INFORMATION_REQUIRED` is used when the proposal is not contradicted but grounded evidence remains incomplete.

Implementation readiness remains advisory. Even the strongest outcome in this phase is only for human review, never execution or approval.

## Real And Synthetic Pilot Outcomes

Run date: July 24, 2026.

Real governed mode:

- 12 proposals reviewed
- 12 `INSUFFICIENT_EVIDENCE`
- 12 `INSUFFICIENT_INFORMATION` suitability results
- current abstention preserved because no Controller-approved active real engineering model exists

Synthetic evaluation mode:

- 12 proposals reviewed
- 7 `NOT_SUITABLE`
- 3 `REVISION_REQUIRED`
- 1 `MORE_INFORMATION_REQUIRED`
- 1 `INSUFFICIENT_EVIDENCE`
- 10 revision requests generated

This gives a representative spread across wrong-output, missing-input, incompletely grounded, and abstention scenarios without altering the C1 proposals.

## Protected-File Checksum Audit

The Phase 3C2 workflow snapshots protected files before and after the verification pilot, including:

- legacy retrieval and grounded-answer source files
- Streamlit files
- legacy prompts and schemas
- legacy retrieval and answer artifacts
- governed retrieval artifacts
- governed answer artifacts
- governed graph artifacts
- promotion artifacts
- repair artifacts
- Phase 3C1 artifacts

Current prototype result:

- protected files hashed: 268
- protected-file changes detected during pilot: 0

## Tests

Focused Phase 3C2 tests cover:

- packet construction and schema validation
- exact equation preservation
- real-mode abstention preservation
- determinism
- revision-request generation
- measurement-versus-prediction rejection
- parser and serialization paths
- isolated workflow outputs
- C1 proposal immutability
- protected checksum stability
- documentation presence

## Limitations

- Dimensional verification is conservative and does not claim full unit algebra unless future graph metadata becomes richer.
- Real governed mode still cannot verify a live approved model because none exists as of July 24, 2026.
- No Streamlit integration is attempted in this phase.
- No graph writes, approvals, promotions, or solver execution occur.

## Unresolved Decisions

- what minimum unit metadata should be required before dimensional verification becomes more than partial support;
- when missing boundary conditions should block review versus remain a human-review limitation;
- what evidence threshold should be required to upgrade suitability from potential to suitable in later phases;
- when empirical calibration dependence should block readiness instead of remaining a limitation.

## Rollback

To roll back Phase 3C2, remove only:

- `src/engineering_implementation_verifier/`
- `schemas/engineering_implementation_verifier/`
- `prompts/engineering_implementation_verifier/`
- `tests/engineering_implementation_verifier/`
- `outputs/engineering_implementation_verifier/`
- `docs/phase3/PHASE3C2_IMPLEMENTATION.md`
- the single README link for Phase 3C2

## Preconditions Before Any Future Integration

Before Streamlit integration or any stronger implementation approval workflow, the project still needs:

- at least one real Controller-approved active engineering model;
- clarified unit and dimensional-verification policy;
- clarified suitability-threshold policy;
- clarified human-review and sign-off policy for consequential engineering guidance.
