# Phase 3A1 Implementation

## Purpose

Phase 3A1 adds a completely parallel, offline engineering-knowledge schema and validation prototype that can represent the PI's "what, why, how, and when" requirements without changing the current production graph, retrieval, extraction, prompts, schemas, tests, or outputs.

## Why This Milestone Comes First

- The Builder, Implementer, and Verifier all need a shared structured contract before they can be implemented safely.
- The current production graph stores retrieval-ready entities and triples, but it does not yet represent applicability, invalidity, implementation procedure, or governed update lifecycle with enough precision.
- A parallel schema lets us validate the target data model without risking Phase 2C regressions.

## Architecture

Isolated prototype areas:

- `schemas/engineering_knowledge/`
- `src/engineering_knowledge/`
- `tests/engineering_knowledge/`
- `outputs/engineering_knowledge_prototype/sample_records/`

No production module imports this namespace as part of the current Phase 2C execution path.

## File Structure

- `src/engineering_knowledge/models.py`
  - dataclass and enum definitions
- `src/engineering_knowledge/ids.py`
  - deterministic source-scoped ID generation
- `src/engineering_knowledge/validation.py`
  - model validation and JSON Schema checks
- `src/engineering_knowledge/lifecycle.py`
  - allowed lifecycle transitions and audit history
- `src/engineering_knowledge/serialization.py`
  - deterministic model-to-dict and JSON round trips
- `schemas/engineering_knowledge/*.schema.json`
  - standalone JSON Schemas
- `tests/engineering_knowledge/`
  - isolated prototype tests

## Required Structural Fields

EngineeringKnowledgeRecord requires:

- `record_id`
- `record_type`
- `name`
- `source_scope`
- `provenance`
- `extraction_status`
- `verification_status`
- `created_by`
- `created_at`
- `schema_version`

## Optional Scientific Fields

Supported optional scientific fields include:

- `original_equation`
- `normalized_equation`
- `canonical_equation_key`
- `model_family`
- `purpose`
- `physical_meaning`
- `target_quantities`
- `inputs`
- `outputs`
- `variables`
- `parameters`
- `assumptions`
- `initial_conditions`
- `boundary_conditions`
- `applicable_materials`
- `applicable_regimes`
- `validity_conditions`
- `validity_ranges`
- `invalidity_conditions`
- `calibration_requirements`
- `implementation_procedure`
- `numerical_considerations`
- `alternatives`
- `evidence`
- `evidence_strength`
- `limitations`
- `notes`

Unknown or unsupported scientific fields may remain absent or `null` in this prototype. No fabricated defaults are inserted.

## Status Definitions

Extraction status:

- `extracted`
- `proposed`
- `under_review`

Verification status:

- `unverified`
- `verified`
- `verified_with_limitations`
- `contested`
- `rejected`
- `deprecated`

Evidence strength:

- `unknown`
- `weak`
- `moderate`
- `strong`

## Lifecycle Transitions

Allowed transitions:

- `extracted -> proposed`
- `proposed -> under_review`
- `under_review -> verified`
- `under_review -> verified_with_limitations`
- `under_review -> contested`
- `under_review -> rejected`
- `verified -> contested`
- `verified -> deprecated`
- `verified_with_limitations -> contested`
- `verified_with_limitations -> deprecated`
- `contested -> under_review`
- `contested -> rejected`
- `contested -> verified_with_limitations`

Each transition records:

- prior status
- new status
- actor
- timestamp
- reason
- supporting evidence IDs

## Deterministic ID Policy

The prototype uses readable stable hash prefixes:

- records: `ekr_*`
- evidence: `ev_*`
- verification results: `ver_*`
- proposals: `proposal_*`

Record identity is source-scoped and derived from stable fields such as:

- record type
- paper ID
- page
- section ID
- chunk ID when present
- normalized equation when present
- normalized name fallback

## Canonical Equation Identity Is Deferred

Canonical equation identity remains unresolved by design:

- no automatic canonical merging is performed
- two similar equations from different papers remain separate source-scoped records
- `canonical_equation_key` is optional only

## Evidence And Provenance Rules

Evidence records capture:

- paper
- source file
- page
- section
- chunk
- evidence text
- evidence type
- direct quotation flag
- extraction agent
- verification agent
- evidence strength

Provenance captures:

- paper
- source file
- page
- section
- chunk
- source artifact
- extracting actor
- creation timestamp
- schema version

## Sample Record Selection

Offline sample records were created only under `outputs/engineering_knowledge_prototype/sample_records/` from existing project literature already represented in current synthesized artifacts:

- `paper_02`: point moving heat source model
- `paper_03`: evaporation recoil force
- `paper_03`: temperature-dependent recoil pressure
- `paper_04`: three-dimensional heat conduction equation
- `paper_04`: Gaussian laser heat source
- `paper_05`: porosity response surface

These samples intentionally avoid fabricated units, operating ranges, and unsupported failure claims.

## Validation Behavior

The prototype validates:

- required structural fields
- enum values
- deterministic ID consistency
- evidence and provenance structure
- validity range ordering
- implementation-step ordering
- verification-state evidence requirements
- rationale requirements for contested, rejected, and deprecated statuses
- proposal payload rules by operation
- JSON Schema agreement

This prototype does not implement:

- symbolic dimensional analysis
- automatic unit conversion
- scientific truth scoring
- graph writes
- retrieval integration

## Test Commands

Primary prototype tests:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge -v
```

Relevant regression tests:

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_graph_retrieval tests.test_grounded_answer tests.test_prepare_codex_packets tests.test_extractor_agent -v
```

## Test Results

Local run completed on July 21, 2026 with:

- `.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_knowledge -v`
  - Result: `Ran 32 tests in 0.044s` / `OK`
- `.\.venv\Scripts\python.exe -m unittest tests.test_graph_retrieval tests.test_grounded_answer tests.test_prepare_codex_packets tests.test_extractor_agent tests.test_codex_pipeline -v`
  - Result: `Ran 36 tests in 1.380s` / `OK`

Protected production-file checksums were recorded before implementation work and recomputed after the prototype changes. The protected files matched exactly.

## Known Limitations

- No production-path integration exists yet.
- No canonical equation merging exists.
- No unit normalization or conversion engine exists.
- No authoritative approval logic exists.
- No vector retrieval or connected-subgraph optimization exists.
- No Builder, Implementer, or Verifier execution path exists.

## Explicit Production Isolation Confirmation

This prototype is disconnected from production:

- no production graph files are opened for writing
- no production retrieval path is modified
- no production prompts are changed
- no existing production schemas are changed
- no existing production tests are changed
- no Streamlit behavior is changed

## Rollback Instructions

Rollback is limited to deleting or ignoring these isolated prototype paths:

- `schemas/engineering_knowledge/`
- `src/engineering_knowledge/`
- `tests/engineering_knowledge/`
- `outputs/engineering_knowledge_prototype/`
- this implementation note

Removing those prototype files does not alter the current Phase 2C pipeline.
