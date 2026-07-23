# Phase 3A5 Implementation

## Objective

Phase 3A5 creates the governed engineering-knowledge graph materialization layer that later Graph-RAG and user-facing implementation workflows will query. The design is production-shaped and reusable, but it remains physically isolated from the existing Phase 2C graph and retrieval system until the engineering graph is evaluated.

## Why The Engineering Graph Remains Separate

The current production flat and hierarchical MKGs were designed for extraction-era retrieval, not for governed engineering knowledge with evidence depth, lifecycle state, implementation procedures, and full audit traceability.

Phase 3A5 therefore:

- reuses `networkx.MultiDiGraph`
- reuses portable GraphML and CSV export
- reuses deterministic JSON artifact patterns

but does not reuse the current production node/edge schema as the scientific source of truth.

## Scientific Graph Versus Governance Separation

Decision:

- scientific knowledge is materialized into the engineering graph
- workflow and governance artifacts remain outside the graph in audit stores

Included as scientific/provenance graph nodes:

- `Paper`
- `Section`
- `Evidence`
- `EquationModel`
- `Quantity`
- `Condition`
- `Material`
- `ImplementationProcedure`
- `VerificationResult`

Kept outside the active scientific graph and linked through traceability:

- `UpdateProposal`
- `ControllerDecision`

Rationale:

- future user-facing queries need scientific validation summaries
- proposals and controller actions are governance workflow objects, not active scientific claims
- separating them avoids polluting the scientific graph with nonaccepted workflow state

## Graph Representation Selected

Selected representation:

- `networkx.MultiDiGraph`

Why:

- the repository already depends on NetworkX
- the engineering graph needs directed multiedges
- the graph must remain portable on Windows
- it can be exported to GraphML and CSV while keeping canonical JSON snapshots as the source of truth

Canonical source of truth:

- versioned JSON snapshot

Secondary exports:

- node CSV
- edge CSV
- GraphML

## Node And Edge Contracts

Implemented in:

- `src/engineering_knowledge_graph/node_models.py`
- `src/engineering_knowledge_graph/edge_models.py`
- `schemas/engineering_knowledge_graph/graph_node.schema.json`
- `schemas/engineering_knowledge_graph/graph_edge.schema.json`

Every node has:

- deterministic `node_id`
- `node_type`
- `label`
- structured `attributes`
- `source_record_ids`
- `evidence_ids`
- `provenance`
- `verification_status`
- `lifecycle_status`
- `active`
- `schema_version`
- `introduced_in_version`
- `deprecated_in_version`
- `created_at`
- `created_by`

Every edge has:

- deterministic `edge_id`
- `source_node_id`
- `target_node_id`
- `relation`
- structured `attributes`
- `source_record_ids`
- `evidence_ids`
- `provenance`
- `verification_status`
- `active`
- `schema_version`
- `introduced_in_version`
- `deprecated_in_version`
- `created_at`
- `created_by`

## Controller Decision Gating

Implemented in:

- `src/engineering_knowledge_graph/materializer.py`

Strict gating rules:

- `ACCEPT`: eligible for change planning and isolated graph materialization
- `REQUEST_REVISION`: stored in pending audit only
- `HOLD_FOR_MORE_EVIDENCE`: stored in pending audit only
- `REJECT`: stored in rejected audit only
- malformed or unrecognized decision: rejected from processing and preserved as audit state

Important current outcome:

- all 12 real Phase 3A4 pilot decisions remain held
- they produce zero accepted scientific graph records
- the real dry-run graph is therefore empty by design

## Graph Change Plan

Implemented in:

- `src/engineering_knowledge_graph/change_plan.py`

Each deterministic change plan records:

- `change_plan_id`
- `base_graph_version`
- `controller_decision_id`
- `proposal_id`
- `source_record_id`
- `operation`
- `nodes_to_add`
- `nodes_to_update`
- `nodes_to_deprecate`
- `edges_to_add`
- `edges_to_update`
- `edges_to_deprecate`
- `duplicate_candidates`
- `conflicts`
- `validation_warnings`
- `traceability`
- `eligible_for_apply`
- `created_at`
- `schema_version`

Change plans are generated before any snapshot write.

## Record-To-Graph Mapping

Implemented in:

- `src/engineering_knowledge_graph/materializer.py`

Current deterministic mapping:

- `EngineeringKnowledgeRecord` -> `EquationModel`
- inputs, variables, parameters -> `Quantity` plus `HAS_INPUT`
- outputs -> `Quantity` plus `HAS_OUTPUT`
- assumptions, initial conditions, boundary conditions, validity conditions -> `Condition` plus `REQUIRES_CONDITION`
- invalidity conditions -> `Condition` plus `INVALID_WHEN`
- applicable materials -> `Material` plus `APPLIES_TO_MATERIAL`
- implementation procedure -> `ImplementationProcedure` plus `HAS_PROCEDURE`
- evidence -> `Evidence` plus `DERIVED_FROM`
- section and paper provenance -> `Section`, `Paper`, and `LOCATED_IN`
- verification result -> `VerificationResult` plus `VERIFIED_BY`
- alternative references -> `ALTERNATIVE_TO`

Field-support annotations are preserved in structured node attributes where relevant, especially on `EquationModel`.

Unknown or absent fields are not converted into graph claims.

## Deduplication Policy

Implemented in:

- `src/engineering_knowledge_graph/deduplication.py`

Safe deterministic deduplication:

- exact node reprocessing
- exact edge reprocessing
- paper identity by exact ID
- section identity by exact paper/section/page scope
- evidence identity by exact evidence ID
- material identity by exact normalized text
- exact same accepted record reapplication

Not automatically merged:

- similar equations across papers
- uncertain canonical equation candidates
- ambiguous quantity identities across different records

Instead, uncertain matches become duplicate diagnostics.

## Canonical Equation Issue

`canonical_equation_key` is treated only as a potential duplicate signal.

Phase 3A5 does not automatically merge equations across papers, because canonical engineering-equation identity is still unresolved.

## Conflict Handling

Detected conflicts currently include:

- same stable node ID with different immutable identity data
- duplicate active edge with inconsistent provenance
- stale base graph version
- broken controller/proposal/verification traceability
- deprecation requests with no active graph elements to deprecate

Scientific conflicts are surfaced as ineligible change plans, not resolved automatically.

## Versioning

Implemented in:

- `src/engineering_knowledge_graph/versioning.py`

Snapshot behavior:

- immutable version directories under `snapshots/`
- `current/` contains a copy of the latest selected snapshot
- previous versions are never overwritten
- rollback selects a prior snapshot by copying that version back into `current/`

Version manifest includes:

- `graph_version`
- `parent_version`
- `snapshot_id`
- `applied_change_plan_ids`
- `node_count`
- `edge_count`
- `active_node_count`
- `active_edge_count`
- `pending_count`
- `rejected_count`
- `created_at`
- `created_by`
- `schema_version`
- `content_checksum`

## Dry-Run And Apply Modes

Supported modes:

- `DRY_RUN`
- `APPLY_TO_ISOLATED_GRAPH`

Default:

- `DRY_RUN`

Behavior:

- `DRY_RUN` writes change plans, diagnostics, review reports, and audit stores only
- `APPLY_TO_ISOLATED_GRAPH` applies only eligible accepted plans and writes a new isolated graph snapshot

No production graph artifacts are ever modified.

## Pending And Rejected Stores

Pending and rejected artifacts are persisted outside the active graph under:

- `outputs/engineering_knowledge_graph/pending/`
- `outputs/engineering_knowledge_graph/rejected/`

They preserve:

- controller action
- reason
- requested revisions
- evidence references
- proposal, verification, and decision IDs
- source record ID
- source provenance
- review timestamp

## Traceability

Every materialized node and edge carries provenance sufficient for reverse lookup to:

- controller decision
- verifier result
- reviewed proposal
- original Builder proposal
- Builder packet
- source paper, page, section, and chunk
- source evidence

A traceability index is included in the snapshot and exposed through the read-only API.

## Read-Only Future Consumer API

Implemented in:

- `src/engineering_knowledge_graph/serialization.py`

Read-only functions exposed:

- `load_current_engineering_graph()`
- `get_graph_version()`
- `get_node(node_id)`
- `get_neighbors(node_id, relation=None)`
- `get_equation_record(node_id)`
- `get_evidence_for_node(node_id)`
- `get_applicability_for_equation(node_id)`
- `get_implementation_procedure(node_id)`
- `get_verification_summary(node_id)`
- `get_traceability(node_or_edge_id)`
- `list_pending_items()`
- `list_rejected_items()`

Return values are defensive copies so callers cannot mutate graph state through the API.

## Real Pilot Outcome

Observed on Thursday, July 23, 2026:

- controller decisions processed: 12
- accepted: 0
- held: 12
- eligible change plans: 0
- nodes materialized: 0
- edges materialized: 0
- graph versions created: none

This is expected and correct because the real controller outputs contain no accepted decisions.

## Synthetic Evaluation Outcome

Synthetic evaluation is kept clearly separate from the real pilot.

Observed synthetic behavior:

- accepted synthetic cases can produce versioned isolated snapshots
- one clean accepted synthetic case produced 17 nodes and 20 edges
- duplicate reapplication is idempotent
- malformed, held, revision, and rejected synthetic decisions remain outside active graph

## Tests

Phase 3A5 suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge_graph -p "test_*.py"
```

Phase 3A4 suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge_controller -p "test_*.py"
```

Phase 3A3 suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge_verifier -p "test_*.py"
```

Phase 3A2 suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge_builder -p "test_*.py"
```

Phase 3A1 suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge -p "test_*.py"
```

Relevant Phase 2C and Streamlit regressions:

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_graph_retrieval tests.test_grounded_answer tests.test_prepare_codex_packets tests.test_extractor_agent tests.test_codex_pipeline tests.test_streamlit_app
```

## Known Limitations

- the engineering graph is still isolated from production retrieval
- no vector retrieval or Graph-RAG execution is implemented yet
- no automatic cross-paper canonical-equation merging is performed
- governance and scientific conflicts remain deterministic and conservative
- deprecation support is minimal and record-scoped
- synthetic evaluation uses controlled fixture mutation rather than external scientific review

## Production Integration Criteria

Before production integration, the project still needs:

- accepted real controller decisions
- PI approval for canonical equation identity policy
- evaluated graph-quality results for retrieval readiness
- explicit integration strategy for Graph-RAG query execution
- policy decisions for promotion from isolated graph to production graph

## Rollback

Phase 3A5 can be rolled back by either:

1. selecting a prior isolated snapshot with rollback; or
2. deleting only Phase 3A5 additions:

- `src/engineering_knowledge_graph/`
- `schemas/engineering_knowledge_graph/`
- `tests/engineering_knowledge_graph/`
- `outputs/engineering_knowledge_graph/`
- `docs/phase3/PHASE3A5_IMPLEMENTATION.md`

Then update `docs/phase3/README.md` to remove the Phase 3A5 link.
