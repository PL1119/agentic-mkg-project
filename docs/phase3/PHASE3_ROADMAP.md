# Phase 3 Roadmap

The roadmap below preserves current behavior and avoids implementing all agents at once.

## Recommendation Summary

Safest first milestone:

- A. Introduce a parallel engineering-knowledge schema without changing the existing graph.

Why:

- Highest information gain.
- Lowest regression risk.
- Creates the substrate needed for applicability, verification, and controlled updates.
- Avoids premature production-pipeline surgery.

## Phase 0: Design Freeze And Acceptance

- Objective:
  - Approve the Phase 3 architecture and schema direction.
- Design artifacts:
  - all documents in `docs/phase3/`
- Code likely to be added:
  - none
- Existing code likely to require modification:
  - none
- Test strategy:
  - document review only
- Acceptance criteria:
  - PI approves minimum schema and first milestone
- Rollback plan:
  - none required
- Dependencies:
  - PI decisions
- PI-review checkpoint:
  - yes

## Phase 1: Parallel Engineering-Knowledge Schema Prototype

- Objective:
  - Introduce a parallel offline schema and storage path for engineering knowledge records.
- Design artifacts:
  - schema spec
  - sample records
  - update proposal spec
- Code likely to be added:
  - offline record builders
  - schema validators
  - non-production storage paths
- Existing code likely to require modification:
  - minimal shared utility additions only
- Test strategy:
  - unit tests for schema validation and lifecycle transitions
- Acceptance criteria:
  - no production graph behavior changes
  - prototype records can represent what/how/why/when
- Rollback plan:
  - remove parallel prototype path; production remains unchanged
- Dependencies:
  - schema approval
- PI-review checkpoint:
  - yes

## Phase 2: Offline Equation-Applicability Extraction Prototype

- Objective:
  - Prototype extraction of applicability, units, assumptions, IC/BC, and invalid regimes into the parallel schema.
- Design artifacts:
  - extractor contract
  - applicability rubric
- Code likely to be added:
  - offline extraction prototype
  - evaluation scripts
- Existing code likely to require modification:
  - none in production path if kept parallel
- Test strategy:
  - fixture-based extraction tests
  - precision review on a small curated corpus
- Acceptance criteria:
  - structured applicability fields populate with provenance
  - production outputs remain unchanged
- Rollback plan:
  - disable or remove offline prototype path
- Dependencies:
  - Phase 1 artifacts
- PI-review checkpoint:
  - yes

## Phase 3: Controlled Update Proposal Layer

- Objective:
  - Represent candidate graph changes as auditable proposals rather than direct writes.
- Design artifacts:
  - proposal schema
  - duplicate/conflict policy
- Code likely to be added:
  - proposal serializer
  - version metadata
  - review-state manager
- Existing code likely to require modification:
  - future Builder integration points only
- Test strategy:
  - lifecycle tests
  - duplicate/conflict tests
- Acceptance criteria:
  - no authoritative graph write occurs without controller path
- Rollback plan:
  - proposal artifacts remain separate from production graph
- Dependencies:
  - Phase 1 schema
- PI-review checkpoint:
  - yes

## Phase 4: Retrieval Upgrade Prototype

- Objective:
  - Improve retrieval over the parallel engineering records while keeping current retrieval intact.
- Design artifacts:
  - ranking spec
  - support-bundle format
- Code likely to be added:
  - parallel retrieval prototype
  - connected support expansion
- Existing code likely to require modification:
  - optional additive query path only
- Test strategy:
  - retrieval relevance tests
  - applicability-filter tests
- Acceptance criteria:
  - current `src.graph_retrieval.py` behavior preserved unless explicitly opting into prototype
- Rollback plan:
  - revert to current retrieval path only
- Dependencies:
  - parallel records from Phases 1-2
- PI-review checkpoint:
  - yes

## Phase 5: Implementer Prototype

- Objective:
  - Add a non-authoritative engineering request solver over the parallel knowledge store.
- Design artifacts:
  - Implementer I/O contract
- Code likely to be added:
  - request decomposition
  - missing-information detector
  - implementation-plan emitter
- Existing code likely to require modification:
  - none required in production graph path
- Test strategy:
  - request fixtures
  - unsupported-condition tests
- Acceptance criteria:
  - no silent unsupported model selection
- Rollback plan:
  - disable Implementer path
- Dependencies:
  - upgraded retrieval prototype
- PI-review checkpoint:
  - yes

## Phase 6: Verifier Prototype

- Objective:
  - Add a non-authoritative verification layer for equations and implementation artifacts.
- Design artifacts:
  - verification rubric
  - status mapping
- Code likely to be added:
  - checks for transcription, units, dimensional consistency, applicability, and code behavior
- Existing code likely to require modification:
  - none required for current production graph
- Test strategy:
  - verification fixtures
  - contradiction tests
- Acceptance criteria:
  - explicit statuses such as `verified_with_limitations` and `insufficient_information`
- Rollback plan:
  - disable Verifier path
- Dependencies:
  - Implementer prototype or standalone subject records
- PI-review checkpoint:
  - yes

## Evaluation Of Candidate First Milestones

### A. Introduce a parallel engineering-knowledge schema without changing the existing graph

- Verdict: best first milestone
- Reason:
  - safest
  - highest leverage
  - enables all later work

### B. Add an offline equation-applicability extraction prototype

- Verdict: good second milestone
- Reason:
  - valuable, but depends on a target schema

### C. Upgrade the production Builder immediately

- Verdict: not recommended first
- Reason:
  - too risky before the schema, lifecycle, and controller exist

### D. Prototype connected-subgraph retrieval

- Verdict: useful, but after schema work
- Reason:
  - retrieval quality improves only once richer records exist

### E. Add the Implementer

- Verdict: too early
- Reason:
  - would have to operate over inadequate current semantics

### F. Add the Verifier

- Verdict: too early as first milestone
- Reason:
  - verification targets and lifecycle are not yet defined well enough
