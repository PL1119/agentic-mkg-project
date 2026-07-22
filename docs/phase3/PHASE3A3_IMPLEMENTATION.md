# Phase 3A3 Implementation

## Objective

Phase 3A3 adds a completely parallel, offline Verifier prototype that reviews Phase 3A2 Builder proposals and candidate `EngineeringKnowledgeRecord` objects, emits structured non-authoritative verification results, and recommends conservative lifecycle outcomes without touching the production graph, retrieval path, grounded-answer path, prompts, schemas, or Streamlit behavior.

This milestone directly addresses the PI requirement for an independent Verifier that can separately assess transcription, variables, units, applicability, assumptions, implementation completeness, evidence traceability, and inference quality.

## Isolated Scope

Verifier-only additions:

- `src/engineering_knowledge_verifier/`
- `prompts/engineering_knowledge_verifier/`
- `schemas/engineering_knowledge_verifier/`
- `tests/engineering_knowledge_verifier/`
- `outputs/engineering_knowledge_verifier_prototype/`
- `docs/phase3/PHASE3A3_IMPLEMENTATION.md`

Modified documentation only:

- `docs/phase3/README.md`

No production module imports the Verifier package in the current Phase 2C execution path.

## Input Artifact Choice

Selected primary source:

- `outputs/engineering_knowledge_builder_prototype/update_proposals/*.json`

Joined supporting source:

- `outputs/engineering_knowledge_builder_prototype/raw_outputs/*.json`

Why:

- The Builder proposal is the strongest anchor because it already contains the proposed `EngineeringKnowledgeRecord` and field-support annotations.
- The matching Builder raw output contributes confidence notes and unsupported-field notes without mutating any Phase 3A2 artifact.
- The embedded Builder source packet preserves paper, page, section, chunk, source-text, and source-artifact provenance in the same deterministic join.

The selected input unit is recorded as:

- `proposal_anchored_join`

## Verifier Input Packet

Implemented in:

- `src/engineering_knowledge_verifier/input_packets.py`
- `schemas/engineering_knowledge_verifier/verifier_input_packet.schema.json`

Required packet fields:

- `verifier_packet_id`
- `source_builder_packet_id`
- `engineering_record`
- `update_proposal`
- `field_support_annotations`
- `builder_confidence_notes`
- `builder_unsupported_notes`
- `source_evidence`
- `source_provenance`
- `original_equation_text`
- `normalized_equation_text`
- `source_text_context`
- `existing_variable_definitions`
- `existing_assumptions`
- `applicable_materials`
- `applicable_regimes`
- `implementation_guidance`
- `schema_version`

Packet identity is deterministic and source-scoped through `generate_verifier_packet_id(...)`.

## Verification Categories

Implemented in:

- `src/engineering_knowledge_verifier/output_models.py`
- `src/engineering_knowledge_verifier/checks.py`

Supported categories:

- `TRANSCRIPTION`
- `VARIABLE_DEFINITION`
- `UNIT`
- `DIMENSIONAL`
- `ASSUMPTION`
- `INITIAL_CONDITION`
- `BOUNDARY_CONDITION`
- `MATERIAL_APPLICABILITY`
- `REGIME_APPLICABILITY`
- `VALIDITY_RANGE`
- `INVALIDITY`
- `IMPLEMENTATION`
- `NUMERICAL`
- `EVIDENCE`
- `INFERENCE`

Each category produces its own `VerificationCheckResult` and is never collapsed into a single confidence score.

## Category Result Model

Implemented in:

- `src/engineering_knowledge_verifier/output_models.py`
- `schemas/engineering_knowledge_verifier/verifier_output.schema.json`

`VerificationCheckResult` includes:

- `category`
- `status`
- `summary`
- `findings`
- `evidence_ids`
- `affected_fields`
- `severity`
- `confidence`
- `required_follow_up`
- `verifier_notes`
- `review_mode`

Supported statuses:

- `supported`
- `supported_with_limitations`
- `unsupported`
- `contradicted`
- `insufficient_information`
- `not_applicable`
- `not_checked`

Supported severities:

- `informational`
- `minor`
- `major`
- `critical`

## Overall VerificationResult Contract

Implemented in:

- `src/engineering_knowledge_verifier/output_models.py`
- `src/engineering_knowledge_verifier/parser.py`
- `src/engineering_knowledge_verifier/verifier.py`

Phase 3A3 preserves the Phase 3A1 core verification contract and extends it inside the isolated Verifier package with:

- `verification_id`
- `subject_record_id`
- `source_proposal_id`
- `verifier_packet_id`
- `verifier_identity`
- `verifier_version`
- `category_results`
- `overall_status`
- `overall_summary`
- `supported_claims`
- `unsupported_claims`
- `contradicted_claims`
- `missing_information`
- `limitations`
- `requested_revisions`
- `recommended_lifecycle_status`
- `evidence`
- `timestamp`
- `schema_version`
- `authoritative: false`
- `assessment_mode`

Supported lifecycle recommendations:

- `proposed`
- `under_review`
- `verified`
- `verified_with_limitations`
- `contested`
- `rejected`

Current policy is intentionally conservative:

- `verified` requires universal category support and adequate evidence
- `verified_with_limitations` requires explicit limitations
- `contested` and `rejected` are reserved for meaningful contradictions or major unsupported scientific claims
- `under_review` is preferred whenever evidence is incomplete

## Deterministic Checks

Implemented in:

- `src/engineering_knowledge_verifier/checks.py`

Deterministic checks currently cover:

- proposal operation consistency
- unsupported non-unverified Builder status detection
- provenance completeness
- duplicate evidence-reference detection
- evidence-ID validity through parsing
- validity-range bound ordering
- missing validity-range unit text
- implementation-step ordering
- duplicate implementation order values
- missing required inputs
- incomplete inferred-claim metadata
- placeholder or empty scientific claims
- required annotation evidence for major inferred narrative fields

These checks can reject or limit claims, but they do not by themselves mark a record scientifically verified.

## Scientific-Review Prompt

Implemented in:

- `prompts/engineering_knowledge_verifier/verifier_system_prompt.md`
- `prompts/engineering_knowledge_verifier/verifier_task_prompt.md`
- `src/engineering_knowledge_verifier/prompt_builder.py`

Prompt safeguards require the Verifier to:

- review the Builder output independently
- use only the supplied packet and cited evidence
- distinguish absence of evidence from invalidity
- never invent ranges, units, materials, assumptions, boundary conditions, or failure conditions
- treat direct claims and inferred claims differently
- require stronger support for inferred applicability and implementation claims
- identify missing information instead of guessing
- preserve provenance exactly
- emit structured JSON only
- remain non-authoritative
- recommend revisions rather than silently rewriting claims

## Offline Execution Flow

Implemented in:

- `src/engineering_knowledge_verifier/verifier.py`
- `src/engineering_knowledge_verifier/proposal_review.py`
- `src/engineering_knowledge_verifier/diagnostics.py`

Supported workflow:

- generate deterministic Verifier packets from Phase 3A2 artifacts
- generate Verifier prompt bundles
- save packets
- save raw Verifier outputs
- parse and validate structured outputs
- retain malformed raw outputs
- emit validated non-authoritative verification results
- emit reviewed non-authoritative proposal copies
- emit diagnostics and Markdown review reports

The current pilot path is deterministic and offline. It is intentionally separated from future LLM-based scientific review even though the output schema already supports that later extension.

## Reviewed Proposal Behavior

Implemented in:

- `src/engineering_knowledge_verifier/proposal_review.py`

Each reviewed proposal:

- is written to a separate Verifier-only output directory
- preserves a link to the original Builder proposal
- appends verification metadata, limitations, revisions, and recommendation
- remains non-authoritative
- never overwrites the original Builder proposal
- never modifies the proposed record silently
- never writes to the production graph

## Pilot Dataset

Real pilot records reviewed:

- 12 Phase 3A2 Builder proposals and their associated records

Generated artifacts:

- 12 Verifier packets
- 12 raw outputs
- 12 validated verification results
- 12 reviewed proposals
- 0 rejected outputs for the real pilot

Representative records include:

- Evaporation recoil force
- Temperature-dependent recoil pressure
- Point moving heat source model
- Three-dimensional heat conduction equation
- Gaussian laser heat source
- Porosity response surface

## Synthetic Negative Cases

Implemented under:

- `tests/engineering_knowledge_verifier/fixtures/synthetic_negative_cases.json`

Current synthetic cases:

- missing provenance
- unsupported material applicability
- unsupported validity range
- implementation missing required inputs
- missing inference rationale
- unsupported verified status

These fixtures are explicitly separated from real scientific records.

## Diagnostics

Generated under:

- `outputs/engineering_knowledge_verifier_prototype/diagnostics/summary.json`
- `outputs/engineering_knowledge_verifier_prototype/diagnostics/summary.md`
- `outputs/engineering_knowledge_verifier_prototype/diagnostics/synthetic_negative_case_results.json`
- `outputs/engineering_knowledge_verifier_prototype/diagnostics/prompt_manifest.json`
- `outputs/engineering_knowledge_verifier_prototype/review_reports/pilot_review_report.md`
- `outputs/engineering_knowledge_verifier_prototype/review_reports/synthetic_negative_case_report.md`

Final pilot summary on July 22, 2026:

- verifier packets: 12
- outputs received: 12
- outputs parsed: 12
- results validated: 12
- results rejected: 0
- recommended lifecycle statuses: 12 `under_review`
- category results: 180 total across 15 categories
- supported findings: 22
- supported-with-limitations findings: 59
- insufficient-information findings: 87
- not-checked findings: 12
- contradicted findings: 0
- unsupported findings: 0
- provenance-complete results: 12/12
- results with evidence: 12/12
- records requiring revision: 12
- records missing information: 12
- synthetic negative-case detection: 6/6, rate `1.0`

## Test Commands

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

Relevant Phase 2C regressions:

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_graph_retrieval tests.test_grounded_answer tests.test_prepare_codex_packets tests.test_extractor_agent tests.test_codex_pipeline
```

## Test Results

Observed results on July 22, 2026:

- Phase 3A3: `Ran 31 tests` / `OK`
- Phase 3A2: `Ran 22 tests` / `OK`
- Phase 3A1: `Ran 32 tests` / `OK`
- Relevant Phase 2C regressions: `Ran 36 tests` / `OK`

## Protected Production Checksum Verification

Protected items were hashed before and after Verifier work. Verified unchanged:

- `src/graph_retrieval.py`
- `src/grounded_answer.py`
- `src/graph_builder.py`
- `src/tree_graph_builder.py`
- `src/prepare_codex_packets.py`
- `src/agents/extractor_agent.py`
- `src/agents/verifier_agent.py`
- existing production prompts under `prompts/`
- pre-existing production schemas under `schemas/`
- `outputs/codex_synthesized/graphs/flat_agentic_mkg_nodes.csv`
- `outputs/codex_synthesized/graphs/flat_agentic_mkg_edges.csv`
- `outputs/codex_synthesized/synthesized_mkg.json`
- `outputs/retrieval/how_is_recoil_pressure_modeled_top5.json`
- `outputs/answers/how_is_recoil_pressure_modeled_answer.json`
- Phase 3A2 validated records under `outputs/engineering_knowledge_builder_prototype/validated_records/`
- Phase 3A2 proposals under `outputs/engineering_knowledge_builder_prototype/update_proposals/`

## Known Limitations

- The current pilot is deterministic and offline; it does not perform live scientific judgment with an external model.
- Dimensional analysis is intentionally shallow and does not attempt full symbolic algebra.
- Cross-paper comparison evidence is not yet supported.
- Material scope, validity ranges, units, and invalidity conditions remain conservative when source support is missing.
- No graph writes, retrieval integration, grounded-answer integration, Streamlit integration, controller approval, implementer execution, vector retrieval, or distributed collaboration are included.

## Deterministic Validation Versus Scientific Verification

Phase 3A3 explicitly separates:

- deterministic structural validation, provenance checking, and packet-level consistency
- scientific verification categories that later live-agent review can deepen without changing the schema

The current Verifier can reject unsupported structure and identify missing evidence, but it does not claim authoritative scientific truth.

## Production Disconnect Confirmation

Confirmed:

- no production graph files were opened for writing by the Verifier pilot
- no production retrieval code was modified
- no grounded-answer code was modified
- no production prompts were modified
- no pre-existing production schemas were modified
- no Streamlit behavior was modified
- no Phase 3A2 output was overwritten
- all Phase 3A3 files can be removed without breaking Phase 2C, Phase 3A1, or Phase 3A2 behavior

## Rollback

Phase 3A3 can be rolled back by deleting only Verifier-specific additions:

- `src/engineering_knowledge_verifier/`
- `prompts/engineering_knowledge_verifier/`
- `schemas/engineering_knowledge_verifier/`
- `tests/engineering_knowledge_verifier/`
- `outputs/engineering_knowledge_verifier_prototype/`
- `docs/phase3/PHASE3A3_IMPLEMENTATION.md`

Then update `docs/phase3/README.md` to remove the Phase 3A3 link.
