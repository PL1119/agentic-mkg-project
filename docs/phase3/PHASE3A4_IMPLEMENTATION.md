# Phase 3A4 Implementation

## Objective

Phase 3A4 adds a completely isolated Engineering Knowledge Graph Update Controller prototype that reads Phase 3A3 reviewed proposals, applies deterministic scientific-editor rules, and emits recommendation artifacts describing what should happen next without reading or writing the production graph.

The controller is intentionally disconnected from graph mutation, retrieval, grounded answering, Streamlit, and all production prompts and schemas.

## Isolated Scope

Controller-only additions:

- `src/engineering_knowledge_controller/`
- `schemas/engineering_knowledge_controller/`
- `tests/engineering_knowledge_controller/`
- `outputs/engineering_knowledge_controller_prototype/`
- `docs/phase3/PHASE3A4_IMPLEMENTATION.md`

Modified documentation only:

- `docs/phase3/README.md`

## Input Artifact Choice

Selected primary source:

- `outputs/engineering_knowledge_verifier_prototype/reviewed_proposals/*.json`

Joined supporting source:

- `outputs/engineering_knowledge_verifier_prototype/verification_results/*.json`

Why:

- Reviewed proposals are the authoritative Phase 3A4 entry point because they preserve Builder intent plus Verifier recommendation metadata.
- Linked verification results recover category-level findings without reading any production graph artifact.
- Embedded Builder payloads preserve paper, section, page, chunk, provenance, and evidence traceability in a single deterministic join.

The selected input unit is:

- `reviewed_proposal_plus_verification_result`

## Controller Packet

Implemented in:

- `src/engineering_knowledge_controller/input_packets.py`
- `schemas/engineering_knowledge_controller/controller_input_packet.schema.json`

Each deterministic packet includes:

- `controller_packet_id`
- `reviewed_proposal_id`
- `original_builder_proposal_id`
- `source_builder_packet_id`
- `verification_result_id`
- `subject_record_id`
- full reviewed proposal payload
- full verification result payload
- traceability block with paper, section, page, chunk, provenance, and artifact linkage
- Builder limitations
- Verifier limitations
- requested revisions
- evidence references
- `schema_version`

## Decision Model

Implemented in:

- `src/engineering_knowledge_controller/output_models.py`
- `schemas/engineering_knowledge_controller/controller_decision.schema.json`

Supported graph actions:

- `ACCEPT`
- `REQUEST_REVISION`
- `HOLD_FOR_MORE_EVIDENCE`
- `REJECT`

Each decision includes:

- deterministic `decision_id`
- linked packet, proposal, verification, and record IDs
- controller action
- reasoning summary
- reasoning details
- blocking issues
- requested revisions
- supporting evidence
- controller identity and version
- `authoritative: false`
- traceability block
- severity

## Deterministic Rules

Implemented in:

- `src/engineering_knowledge_controller/rules.py`

Current controller rules:

- missing provenance cannot be accepted and is rejected
- incomplete traceability cannot be accepted and is rejected
- contradicted verifier findings are rejected
- major unsupported scientific claims are rejected
- `contested` or `rejected` verifier lifecycle recommendations are rejected
- insufficient information leads to `HOLD_FOR_MORE_EVIDENCE`
- `under_review` or `proposed` verifier recommendations lead to `HOLD_FOR_MORE_EVIDENCE`
- lack of visible evidence references leads to `HOLD_FOR_MORE_EVIDENCE`
- `verified_with_limitations`, supported-with-limitations findings, or explicit revision requests lead to `REQUEST_REVISION`
- `verified` plus fully supported category findings and complete traceability lead to `ACCEPT`

The controller never invents evidence, never rewrites Verifier conclusions, and never silently upgrades Builder output.

## Prototype Outputs

Generated under:

- `outputs/engineering_knowledge_controller_prototype/packets/`
- `outputs/engineering_knowledge_controller_prototype/decisions/`
- `outputs/engineering_knowledge_controller_prototype/recommendation_reports/`
- `outputs/engineering_knowledge_controller_prototype/diagnostics/`
- `outputs/engineering_knowledge_controller_prototype/traceability/`

Recommendation artifacts only are produced. No graph mutations occur.

## Pilot Results

Observed on Thursday, July 23, 2026:

- reviewed proposals: 12
- accepted: 0
- requiring revision: 0
- held: 12
- rejected: 0
- provenance completeness: 12/12
- traceability completeness: 12/12

The all-hold outcome is expected because the Phase 3A3 verifier conservatively marked all real pilot records as `under_review`.

## Diagnostics

Implemented in:

- `src/engineering_knowledge_controller/diagnostics.py`

Generated diagnostics include:

- number of reviewed proposals
- number accepted
- number requiring revision
- number held
- number rejected
- decision distribution
- common rejection reasons
- common revision reasons
- provenance completeness
- traceability completeness

## Recommendation Report

Generated under:

- `outputs/engineering_knowledge_controller_prototype/recommendation_reports/controller_recommendation_report.md`

The report shows, per proposal:

- record name
- source paper and page
- reviewed proposal ID
- Verifier recommendation
- controller action
- reasoning summary
- requested revisions
- evidence references
- traceability status

## Tests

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

## Protected Production Boundaries

Confirmed unchanged by design and checksum verification:

- `src/graph_retrieval.py`
- `src/grounded_answer.py`
- `src/graph_builder.py`
- `src/tree_graph_builder.py`
- `src/prepare_codex_packets.py`
- `src/agents/extractor_agent.py`
- `src/agents/verifier_agent.py`
- `app/streamlit_app.py`
- production prompts under `prompts/`
- pre-existing production schemas under `schemas/`
- production graph artifacts
- retrieval outputs
- grounded-answer outputs
- Phase 3A3 reviewed proposals and verification results

## Known Limitations

- The controller is deterministic and does not perform new scientific reasoning beyond the Verifier findings it receives.
- The controller does not read any existing engineering knowledge graph, so it cannot detect duplicate concepts or canonical-equation collisions.
- Real pilot outputs currently cluster into `HOLD_FOR_MORE_EVIDENCE` because the Verifier remains conservative.
- No Neo4j writes, graph-builder edits, retrieval integration, Streamlit integration, or automatic controller approval are included.

## Production Disconnect Confirmation

Confirmed:

- no production graph files were read as controller inputs
- no production graph files were opened for writing
- no retrieval code was modified
- no grounded-answer code was modified
- no Streamlit behavior was modified
- no production prompts were modified
- no pre-existing production schemas were modified
- no Verifier outputs were overwritten
- all Phase 3A4 files can be deleted without breaking earlier phases

## Rollback

Phase 3A4 can be rolled back by deleting only controller-specific additions:

- `src/engineering_knowledge_controller/`
- `schemas/engineering_knowledge_controller/`
- `tests/engineering_knowledge_controller/`
- `outputs/engineering_knowledge_controller_prototype/`
- `docs/phase3/PHASE3A4_IMPLEMENTATION.md`

Then update `docs/phase3/README.md` to remove the Phase 3A4 link.
