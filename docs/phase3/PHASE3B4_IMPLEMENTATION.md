# Phase 3B4 Implementation

Date: July 23, 2026

## Objective

Phase 3B4 adds a governed promotion workflow for real engineering-knowledge proposals without automatically approving any held record. The implementation introduces a review-first package that audits every real Phase 3A2-Phase 3A4 proposal, generates PI-readable review packets, supports explicit approval artifacts, and only allows graph population from validated manual decisions.

The implementation is isolated in `src/engineering_knowledge_promotion/` and leaves the current production governed graph untouched in default `REVIEW_ONLY` mode.

## Relationship To The PI Assignment

This phase operationalizes the intended Builder -> Verifier -> Controller -> governed-graph workflow by inserting an explicit human-review and promotion gate between the existing held proposal inventory and any future real governed retrieval.

## Real Pending Proposal Inventory

Source artifacts loaded:

- `outputs/engineering_knowledge_builder_prototype/`
- `outputs/engineering_knowledge_verifier_prototype/`
- `outputs/engineering_knowledge_controller_prototype/`
- `outputs/engineering_knowledge_graph/pending/`

Real review-only results:

- Proposals audited: `12`
- Review packets generated: `12`
- Explicit decisions loaded: `0`
- Approved records: `0`
- Approved-with-limitations records: `0`
- Graph plans created: `0`
- Graph versions created: `0`

Artifacts written:

- `outputs/engineering_knowledge_promotion/audits/`
- `outputs/engineering_knowledge_promotion/review_packets/`
- `outputs/engineering_knowledge_promotion/candidate_decisions/`
- `outputs/engineering_knowledge_promotion/diagnostics/summary.json`
- `outputs/engineering_knowledge_promotion/diagnostics/checksum_audit.json`
- `outputs/engineering_knowledge_promotion/promotion_results/result.json`
- `outputs/engineering_knowledge_promotion/review_reports/review_report.md`
- `outputs/engineering_knowledge_promotion/comparisons/`

## Why Proposals Were Held

All 12 real proposals remain in `HOLD_FOR_MORE_EVIDENCE`.

Observed hold-reason distribution from `outputs/engineering_knowledge_promotion/diagnostics/summary.json`:

- `MISSING_INVALIDITY_INFORMATION`: `24`
- `MISSING_IMPLEMENTATION_DETAIL`: `19`
- `DIMENSIONAL_UNCERTAINTY`: `12`
- `INFERRED_FIELD_TOO_STRONG`: `12`
- `INSUFFICIENT_EVIDENCE`: `12`
- `MISSING_APPLICABILITY_EVIDENCE`: `12`
- `MISSING_UNITS`: `12`
- `MISSING_VALIDITY_RANGE`: `12`
- `MISSING_VARIABLE_DEFINITION`: `12`
- `OTHER`: `50`

Blocking-gap distribution:

- `INSUFFICIENT_EVIDENCE`: `12`
- `MISSING_VARIABLE_DEFINITION`: `12`

Additional audit findings:

- Provenance complete: `5`
- Provenance incomplete: `7`
- Traceability complete: `12`
- Traceability incomplete: `0`

## Hold-Reason Taxonomy

The controller audit now classifies gaps into deterministic categories including:

- `MISSING_INVALIDITY_INFORMATION`
- `MISSING_VALIDITY_RANGE`
- `MISSING_UNITS`
- `MISSING_VARIABLE_DEFINITION`
- `MISSING_PARAMETER_DEFINITION`
- `MISSING_APPLICABILITY_EVIDENCE`
- `MISSING_IMPLEMENTATION_DETAIL`
- `INSUFFICIENT_PROVENANCE`
- `INSUFFICIENT_EVIDENCE`
- `INFERRED_FIELD_TOO_STRONG`
- `TRANSCRIPTION_UNCERTAINTY`
- `DIMENSIONAL_UNCERTAINTY`
- `CONTRADICTION`
- `DUPLICATE_OR_OVERLAPPING_RECORD`
- `GOVERNANCE_POLICY_UNRESOLVED`
- `OTHER`

Each gap records blocking status, source artifact origin, affected fields, and whether the issue is present-but-unlinked or policy-driven.

## Readiness Model

`PromotionReadinessAssessment` records:

- proposal and record identity
- scientific, evidence, provenance, transcription, applicability, validity, invalidity, implementation, verification, and governance status
- blocking gaps
- non-blocking limitations
- readiness class
- readiness score and score breakdown
- recommended action

Real run outcome:

- Readiness class distribution: `MORE_EVIDENCE_REQUIRED = 12`
- Recommended action distribution: `HOLD_FOR_MORE_EVIDENCE = 12`

The readiness score never overrides blocking rules.

## Approval Policy

`validate_decision_semantics()` enforces a conservative policy:

- missing reviewer or reviewer role is rejected
- unsupported decisions are rejected
- `APPROVE_WITH_LIMITATIONS` must carry accepted limitations
- approval cannot bypass blocking gaps
- plain `APPROVE` is rejected when unresolved limitations remain
- rejected controller decisions cannot be promoted directly
- synthetic decisions are rejected in real promotion mode

## Human-Review Packets

Each proposal now has:

- one JSON packet in `outputs/engineering_knowledge_promotion/review_packets/*.json`
- one Markdown packet in `outputs/engineering_knowledge_promotion/review_packets/*.md`

Every packet includes:

- identity and provenance
- equation or model
- purpose and physical meaning
- inputs, outputs, variables, parameters
- assumptions, applicability, validity, invalidity
- implementation guidance
- evidence excerpts
- Builder annotations
- Verifier findings
- Controller rationale
- blocking gaps and non-blocking limitations
- readiness result
- human-review checklist
- consequences of acceptance

## Review-Only Mode

Default mode: `REVIEW_ONLY`

Behavior:

- audits all real pending proposals
- creates readiness assessments and review packets
- writes diagnostics and checksums
- does not read or require approval artifacts
- does not mutate the real governed graph

Confirmed real run result:

- `graph_version_created = null`
- `promoted_record_ids = []`

## Explicit-Approval Mode

Optional mode: `EXPLICIT_APPROVAL`

Behavior:

- loads manually created `PromotionDecision` JSON documents
- validates schema, reviewer identity, and semantic eligibility
- builds deterministic `GraphPromotionPlan` artifacts
- applies only plans that remain eligible after graph validation
- writes a new immutable graph snapshot only after successful validation

No explicit decisions were present in the current real repository state.

## Correction Policy

Supported correction types:

- `TRANSCRIPTION_CORRECTION`
- `PROVENANCE_LINK_CORRECTION`
- `VARIABLE_DEFINITION_LINK`
- `UNIT_LINK_CORRECTION`
- `FIELD_SUPPORT_DOWNGRADE`
- `LIMITATION_ADDITION`

Guardrails:

- original Builder records are never mutated
- unsupported scientific enrichment is not allowed
- corrections that change scientific meaning are rejected
- corrections are carried as explicit artifacts into promotion planning

## Promotion-Decision Contract

`PromotionDecision` requires:

- `promotion_decision_id`
- `proposal_id`
- `record_id`
- `reviewer`
- `reviewer_role`
- `decision`
- `approved_with_limitations`
- `accepted_limitations`
- `required_warnings`
- `required_record_corrections`
- `rationale`
- `supporting_verification_ids`
- `supporting_evidence_ids`
- `source_controller_decision_id`
- `timestamp`
- `schema_version`

Supported decisions:

- `APPROVE`
- `APPROVE_WITH_LIMITATIONS`
- `REQUEST_REVISION`
- `HOLD_FOR_MORE_EVIDENCE`
- `REJECT`
- `DUPLICATE`

No path defaults to approval.

## Graph-Promotion Plan

`GraphPromotionPlan` captures:

- base graph version
- source proposal and controller decision
- promotion decision
- explicit corrections
- nodes and edges to add
- nodes to update or deprecate
- duplicate candidates and conflicts
- required limitations and downstream warnings
- deterministic plan signature
- apply eligibility

Approved limitations and required warnings are now propagated into:

- equation-model node attributes in `src/engineering_knowledge_graph/materializer.py`
- retrieval candidate and support-bundle models in `src/engineering_graph_retrieval/`
- grounded answer limitations in `src/grounded_engineering_answer/answer_builder.py`

## Immutable Graph Versioning

Explicit promotion uses existing Phase 3A5 immutable snapshot mechanics:

- no overwrite of prior snapshots
- new version created through `_persist_snapshot()`
- parent version preserved
- current pointer moves only after successful apply
- rollback target remains the previous graph version

No real immutable graph version was created in the current review-only pass.

## Pilot Candidate Recommendations

Current review report recommendation set:

1. `ekr_model_e9d8ea42bf35` - `Porosity response surface`
2. `ekr_model_da243e9d3b62` - `Effective absorptivity model`
3. `ekr_model_b1d26e515722` - `Total extrapolation confidence`

These are only pilot review candidates, not approvals.

## Real Retrieval Validation

Comparison artifacts were generated for 8 real questions in `outputs/engineering_knowledge_promotion/comparisons/`.

Observed real governed behavior:

- eligible candidate count: `0` for all 8 queries
- governed answer outcome: `NO_APPROVED_KNOWLEDGE` for all 8 queries
- legacy retrieval still returns `5` matches for each comparison query

This is the correct current behavior because no real approvals exist yet.

## Real Grounded-Answer Validation

Because the active real governed graph still contains no approved equation models:

- grounded engineering answers abstain with `NO_APPROVED_KNOWLEDGE`
- no synthetic knowledge is used in real mode
- no numerical prediction is executed
- limitations remain visible once carried by a support bundle

## Streamlit Validation

The B3 Streamlit governed mode remains on the intended empty-graph path:

- governed graph version visible
- accepted model count remains zero
- governed mode abstains rather than inventing approval
- legacy mode remains unchanged

## Legacy Comparison

Comparison artifacts confirm that governed mode is currently more conservative than legacy mode because it requires explicit approval:

- governed mode: abstains with `NO_APPROVED_KNOWLEDGE`
- legacy mode: still returns lexical/topological matches

The documentation does not claim governed superiority at this stage; it only records the current governance difference.

## Checksum And Artifact Protection

`outputs/engineering_knowledge_promotion/diagnostics/checksum_audit.json` records SHA-256 listings for:

- Builder outputs
- Verifier outputs
- Controller outputs
- governed graph outputs
- Phase 3B1 outputs
- Phase 3B2 outputs
- B3 Streamlit files
- legacy retrieval and answer source files

The B4 review-only run did not overwrite Builder, Verifier, Controller, or governed-graph production artifacts.

## Tests And Results

New B4 tests:

- `tests/engineering_knowledge_promotion/`

Passing suite results during implementation:

- `python -m unittest discover -s tests/engineering_knowledge_promotion -p "test_*.py"` -> `21 passed`
- `python -m unittest discover -s tests/engineering_graph_retrieval -p "test_*.py"` -> `31 passed`
- `python -m unittest discover -s tests/grounded_engineering_answer -p "test_*.py"` -> `32 passed`
- `python -m unittest discover -s tests/streamlit_phase3 -p "test_*.py"` -> `18 passed`
- `python -m unittest discover -s tests/engineering_knowledge_graph -p "test_*.py"` -> `24 passed`
- `python -m unittest discover -s tests/engineering_knowledge_builder -p "test_*.py"` -> `21 passed, 1 pre-existing failure`
- `python -m unittest discover -s tests/engineering_knowledge_verifier -p "test_*.py"` -> `31 passed`
- `python -m unittest discover -s tests/engineering_knowledge_controller -p "test_*.py"` -> `12 passed`
- `python -m unittest discover -s tests/engineering_knowledge -p "test_*.py"` -> `32 passed`
- `python -m unittest tests.test_streamlit_app` -> `6 passed`

Known unrelated failure still present:

- `tests/engineering_knowledge_builder/test_diagnostics.py`
- failing test: `test_protected_production_file_checksum_stability`
- tracked artifact: `outputs/retrieval/how_is_recoil_pressure_modeled_top5.json`

This checksum regression predates the B4 implementation work and was not modified by the B4 code path.

## Limitations

- no real explicit approval artifacts currently exist
- all real proposals remain held
- no real graph population has occurred yet
- pilot candidates still require PI review
- comparison outputs currently validate abstention behavior rather than populated-graph retrieval

## Human Decisions Still Required

Before any real graph population:

- select which records are eligible for explicit review
- decide whether approval with limitations is acceptable for any candidate
- author explicit `PromotionDecision` artifacts
- approve or reject any narrow correction artifacts

## Rollback Instructions

Because the real run was `REVIEW_ONLY`, rollback is limited to removing Phase 3B4 artifacts if desired:

- remove `outputs/engineering_knowledge_promotion/`
- remove `src/engineering_knowledge_promotion/`
- remove `schemas/engineering_knowledge_promotion/`
- remove `tests/engineering_knowledge_promotion/`
- remove this document and the README link

If a future explicit-approval run creates a graph version, rollback should use the existing Phase 3A5 graph-version rollback target rather than deleting snapshots manually.
