# Phase 3A2 Implementation

## Objective

Phase 3A2 adds a completely parallel, offline Builder prototype that converts existing paper-derived artifacts into deterministic Builder packets, non-authoritative `EngineeringKnowledgeRecord` objects, and non-authoritative `UpdateProposal` objects without touching the production graph, retrieval path, grounded-answer path, prompts, schemas, or Streamlit behavior.

## Isolated Scope

Builder-only additions:

- `src/engineering_knowledge_builder/`
- `prompts/engineering_knowledge_builder/`
- `schemas/engineering_knowledge_builder/`
- `tests/engineering_knowledge_builder/`
- `outputs/engineering_knowledge_builder_prototype/`
- `docs/phase3/PHASE3A2_IMPLEMENTATION.md`

No production module imports the Builder package in the current Phase 2C execution path.

## Input Artifact Choice

Selected primary source:

- `outputs/codex_verified/*.json`

Why:

- It preserves the richest already-checked scientific structure for equations, models, inputs, outputs, assumptions, and phenomena.
- It can be safely augmented with:
  - `outputs/codex_packets/math_mode/*_extractor_packet.json`
  - `outputs/codex_packets/page_mode/*_extractor_packet.json`
  - `outputs/math_chunks/*_chunks.json`
  - page-image provenance under `outputs/page_images/`
- `outputs/codex_synthesized/synthesized_mkg.json` remains useful for later retrieval work, but it is too retrieval-oriented to serve as the primary Builder packet source for exact per-record evidence.

The Builder packet generator inspects:

- mathematical chunk artifacts
- extractor packets
- verifier outputs
- page/chunk provenance
- page-image references

## Builder Packet Schema

Implemented in:

- `src/engineering_knowledge_builder/input_packets.py`
- `schemas/engineering_knowledge_builder/builder_input_packet.schema.json`

Required packet fields:

- `packet_id`
- `paper_id`
- `source_file`
- `page`
- `raw_source_text`
- `equation_text`
- `evidence`
- `source_artifact_path`
- `schema_version`

Supported packet metadata:

- `section_id`
- `section_name`
- `chunk_id`
- `existing_extracted_entities`
- `existing_extracted_relations`
- `variable_definitions`
- `assumptions`
- `phenomena`
- `page_image_reference`
- `equation_id`
- `equation_name`
- `equation_kind`

Packet identity is deterministic and source-scoped through `generate_packet_id(...)`.

## Builder Output Contract

Implemented in:

- `src/engineering_knowledge_builder/output_models.py`
- `schemas/engineering_knowledge_builder/builder_output.schema.json`

Builder output includes:

- `source_packet_id`
- `builder_version`
- `timestamp`
- `candidate_records`
- `field_support_annotations`
- `confidence_notes`
- `unsupported_notes`
- `inferred_field_annotations`
- `rejected_candidates`
- `authoritative`
- `schema_version`

Each output remains non-authoritative and never writes graph files directly.

## Prompt Rules

Implemented in:

- `prompts/engineering_knowledge_builder/builder_system_prompt.md`
- `prompts/engineering_knowledge_builder/builder_task_prompt.md`
- `src/engineering_knowledge_builder/prompt_builder.py`

The prompt explicitly requires the Builder to:

- extract only packet-supported knowledge
- preserve exact provenance
- separate direct support from inference
- avoid inventing units, materials, ranges, or failure claims
- leave unsupported fields absent or unknown
- avoid cross-packet and canonical merging
- keep all output non-authoritative
- avoid verified statuses

## Direct Versus Inferred Labeling

Implemented in Builder-only structures:

- `FieldSupportAnnotation` in `src/engineering_knowledge_builder/output_models.py`

Supported labels:

- `direct`
- `paraphrased`
- `inferred`
- `unknown`
- `not_applicable`

Inference safeguards:

- inferred annotations require rationale
- inferred annotations require supporting evidence IDs
- inferred annotations require confidence
- inferred annotations require a non-authoritative warning

This metadata stays inside the Builder package and Builder outputs, so rollback remains Builder-only.

## Parsing And Validation

Implemented in:

- `src/engineering_knowledge_builder/parser.py`

Behavior:

- rejects malformed JSON
- validates Builder output shape against a Builder-only JSON Schema
- rejects packet mismatches
- rejects missing required provenance
- rejects unsupported verified statuses
- recomputes deterministic record IDs
- recomputes deterministic evidence IDs
- preserves packet linkage
- distinguishes parser failures from candidate validation failures

Valid candidate records are loaded into the Phase 3A1 `EngineeringKnowledgeRecord` schema only after Builder-only checks pass.

## Update Proposal Conversion

Implemented in:

- `src/engineering_knowledge_builder/proposal_conversion.py`

Each valid candidate becomes a non-authoritative `ADD_RECORD` proposal with:

- proposed record
- source packet
- field-support annotations
- Builder identity
- rationale
- evidence IDs
- draft proposal status

Proposal payloads remain parallel and do not read or write the production graph.

## Pilot Dataset

Pilot size:

- 12 source-scoped packets
- 12 raw Builder outputs
- 12 validated records
- 12 update proposals

Coverage:

- recoil-pressure modeling
- heat-source and heat-conduction modeling
- melt-pool/process-physics modeling
- empirical/optimization-style response modeling

Representative records include:

- `paper_02_eq_002` point moving heat source model
- `paper_03_eq_001` evaporation recoil force
- `paper_03_eq_002` temperature-dependent recoil pressure
- `paper_04_eq_001` three-dimensional heat conduction equation
- `paper_04_eq_003` Gaussian laser heat source
- `paper_05_eq_001` porosity response surface

## Diagnostics

Generated under:

- `outputs/engineering_knowledge_builder_prototype/diagnostics/summary.json`
- `outputs/engineering_knowledge_builder_prototype/diagnostics/summary.md`
- `outputs/engineering_knowledge_builder_prototype/diagnostics/review_table.md`
- `outputs/engineering_knowledge_builder_prototype/diagnostics/source_artifact_audit.json`
- `outputs/engineering_knowledge_builder_prototype/diagnostics/prompt_manifest.json`

Final pilot summary:

- input packets: 12
- Builder outputs received: 12
- records parsed: 12
- records validated: 12
- records rejected: 0
- proposals generated: 12
- direct labels: 10
- inferred labels: 46
- unknown labels: 16
- records with evidence: 12/12
- provenance-complete records: 12/12
- records with purpose: 12
- records with physical meaning: 11
- records with applicability: 11
- records with invalidity information: 0
- records with implementation guidance: 12
- duplicate candidate rate: 0.0

Missing-field hotspots:

- `invalidity_conditions`: 12
- `physical_meaning`: 1
- `applicability`: 1

## Test Commands

Phase 3A2 suite:

```powershell
@'
import unittest
suite = unittest.defaultTestLoader.discover('tests/engineering_knowledge_builder')
result = unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(0 if result.wasSuccessful() else 1)
'@ | .\.venv\Scripts\python.exe -
```

Phase 3A1 suite:

```powershell
@'
import unittest
suite = unittest.defaultTestLoader.discover('tests/engineering_knowledge')
result = unittest.TextTestRunner(verbosity=1).run(suite)
raise SystemExit(0 if result.wasSuccessful() else 1)
'@ | .\.venv\Scripts\python.exe -
```

Relevant Phase 2C regressions:

```powershell
@'
import unittest
modules = [
    'tests.test_graph_retrieval',
    'tests.test_grounded_answer',
    'tests.test_prepare_codex_packets',
    'tests.test_extractor_agent',
    'tests.test_codex_pipeline',
]
suite = unittest.TestSuite()
loader = unittest.defaultTestLoader
for name in modules:
    suite.addTests(loader.loadTestsFromName(name))
result = unittest.TextTestRunner(verbosity=1).run(suite)
raise SystemExit(0 if result.wasSuccessful() else 1)
'@ | .\.venv\Scripts\python.exe -
```

## Test Results

Observed results on July 21, 2026:

- Phase 3A2: `Ran 22 tests` / `OK`
- Phase 3A1: `Ran 32 tests` / `OK`
- Relevant Phase 2C regressions: `Ran 36 tests` / `OK`

## Protected Production Checksum Verification

Protected items were hashed before and after implementation. Verified unchanged:

- `src/graph_retrieval.py`
- `src/grounded_answer.py`
- `src/graph_builder.py`
- `src/tree_graph_builder.py`
- `src/prepare_codex_packets.py`
- `src/agents/extractor_agent.py`
- `src/agents/verifier_agent.py`
- existing production prompts in `prompts/`
- pre-existing production schemas in `schemas/`
- `outputs/codex_synthesized/graphs/flat_agentic_mkg_nodes.csv`
- `outputs/codex_synthesized/graphs/flat_agentic_mkg_edges.csv`
- `outputs/codex_synthesized/synthesized_mkg.json`
- `outputs/retrieval/how_is_recoil_pressure_modeled_top5.json`
- `outputs/answers/how_is_recoil_pressure_modeled_answer.json`

## Known Limitations

- The Builder prototype is deterministic and offline; it does not call a live LLM.
- Invalidity conditions remain mostly unsupported in the current source artifacts.
- Units are preserved only when the source artifacts already expose them.
- No canonical equation merging is attempted.
- No graph writes, controller approval, vector retrieval, UI integration, or distributed execution are included.

## Rollback

Phase 3A2 can be rolled back by deleting only Builder-specific additions:

- `src/engineering_knowledge_builder/`
- `prompts/engineering_knowledge_builder/`
- `schemas/engineering_knowledge_builder/`
- `tests/engineering_knowledge_builder/`
- `outputs/engineering_knowledge_builder_prototype/`
- `docs/phase3/PHASE3A2_IMPLEMENTATION.md`

`docs/phase3/README.md` can then be updated to remove the A2 link.

## Production Disconnect Confirmation

Confirmed:

- no production graph files were written
- no production retrieval code was modified
- no grounded-answer code was modified
- no production prompts were modified
- no pre-existing production schemas were modified
- no Streamlit behavior was modified
- no OpenAI API key is required

