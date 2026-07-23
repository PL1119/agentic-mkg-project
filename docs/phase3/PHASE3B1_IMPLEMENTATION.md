# Phase 3B1 Implementation

## Objective

Phase 3B1 adds a reusable, read-only Graph-RAG retrieval layer over the governed engineering graph created in Phase 3A5. It is designed to become the future production retrieval layer, but it remains parallel to the legacy Phase 2C retrieval path until engineering retrieval quality and governance readiness are evaluated.

## Relationship To The Final Platform

The final user-facing engineering platform needs retrieval that can return:

- candidate equations and models
- required inputs and outputs
- applicability and invalidity conditions
- implementation guidance
- verification and governance status
- source evidence and full traceability

Phase 3B1 provides the retrieval contract that later Grounded Engineering Answers and the Implementer Agent can consume without redesigning the retrieval payload shape.

## Legacy Retrieval Baseline

Current repository retrieval in `src/graph_retrieval.py`:

- persisted storage:
  - `outputs/codex_synthesized/graphs/flat_agentic_mkg_nodes.csv`
  - `outputs/codex_synthesized/graphs/flat_agentic_mkg_edges.csv`
  - `outputs/codex_synthesized/synthesized_mkg.json`
- runtime structure:
  - `networkx.MultiDiGraph`
- indexed text:
  - node display labels
  - descriptions
  - equation text
  - LaTeX
  - inputs, outputs, assumptions, phenomena, evidence
  - source paper and section text
- ranking:
  - TF-IDF over per-node text
  - cosine similarity
  - small equation/model intent multiplier
- graph expansion:
  - top-k nodes
  - one-hop incident neighbors
  - unrestricted subgraph assembly over selected nodes
- provenance handling:
  - paper, page, and section fields are returned when available
  - equation detail lookup is rebuilt from `synthesized_mkg.json`
- limitations:
  - no governance filter
  - no engineering applicability reasoning
  - no score decomposition beyond lexical similarity
  - no bounded relation-aware support-bundle assembly
  - no verification or controller visibility

## Reference Papers

Phase 3B1 uses only methods supported by accessible uploaded paper content and the repository paper analysis in `docs/phase3/REFERENCE_PAPER_ANALYSIS.md`.

### RAGraph

Explicitly supported by the paper:

- query-specific retrieval can improve downstream graph reasoning
- too much retrieved context can introduce noise

Inferred:

- compact context units are safer than unrestricted graph expansion

Unavailable from accessible materials:

- production-ready, auditable engineering QA retrieval design

Adopted here:

- retrieval should be bounded and noise-aware

Deferred:

- learned graph retrieval over embeddings
- graph-learning augmentation

### G-Retriever

Explicitly supported by the paper:

- retrieve connected graph context, not just isolated nodes
- reduce hallucination by grounding generation in a selected support subgraph
- keep retrieved context bounded

Inferred:

- connected support bundles are more useful than flat top-k node lists for engineering QA

Unavailable from accessible materials:

- a governance-aware engineering applicability layer

Adopted here:

- candidate-first retrieval
- connected support-subgraph assembly
- explainable grounded context

Deferred:

- learned embeddings
- PCST optimization
- graph-encoder soft prompts

### Buehler Ontologic Multi-Agent Paper

Explicitly supported by the paper:

- graph structures should support interpretability, not only retrieval
- specialized agents and review roles help keep scientific workflows auditable

Inferred:

- the retrieval contract should be rich enough for future expert-agent use

Unavailable from accessible materials:

- a paper-specific public repository with complete implementation details
- a formal governed graph-update lifecycle equivalent to this repo's Controller path

Adopted here:

- retrieval bundles preserve evidence, provenance, and governance state
- interfaces are shaped for future agent collaboration

Deferred:

- autonomous tool-using agents
- live multi-agent orchestration

## Engineering Retrieval Design

Implemented package:

- `src/engineering_graph_retrieval/`

Key components:

- `query_models.py`
- `query_understanding.py`
- `indexing.py`
- `lexical_retrieval.py`
- `candidate_ranking.py`
- `applicability.py`
- `subgraph_expansion.py`
- `support_bundle.py`
- `comparison.py`
- `retrieval.py`

### Path Deviation

To evaluate accepted synthetic knowledge without touching Phase 3A5 outputs, Phase 3B1 creates an internal synthetic graph workspace under:

- `outputs/engineering_graph_retrieval/_synthetic_graph_workspace/`

This workspace is only used to materialize isolated synthetic accepted records for retrieval evaluation. It is not used in real mode and does not modify Phase 3A5 graph artifacts.

## Eligibility And Governance Filters

Only knowledge already materialized into the active engineering graph is eligible.

Current B1 eligibility rules:

- active graph node required
- `EquationModel` node required
- non-rejected lifecycle required
- accepted materialized provenance implied by A5 graph membership
- complete traceability preferred and scored
- real mode never mixes in synthetic graph material

Not eligible:

- held Controller decisions
- revision-requested items
- rejected items
- deprecated nodes by default
- pending knowledge as accepted results

Pending matches can only appear in a separate informational lane when explicitly requested and are clearly marked as not approved.

## Query Contract

Implemented in:

- `src/engineering_graph_retrieval/query_models.py`

`EngineeringQuery` includes:

- `query_id`
- `natural_language_query`
- `requested_target_quantities`
- `known_inputs`
- `known_materials`
- `known_operating_conditions`
- `known_regimes`
- `requested_output`
- `requested_task_type`
- `implementation_requested`
- `evidence_requirement`
- `maximum_candidates`
- `maximum_support_nodes`
- `retrieval_mode`
- `parsed_constraints`
- `unresolved_query_requirements`
- `schema_version`

## Query Understanding

Implemented in:

- `src/engineering_graph_retrieval/query_understanding.py`

The first version is deterministic and auditable:

- preserves the original query exactly
- identifies target quantities from explicit keywords
- detects synthetic or explicitly labeled material phrases without inventing materials
- detects numeric operating-condition phrases such as `1200 K`
- captures regime cues only when explicit text is present
- records every extracted constraint with:
  - source phrase
  - normalized value
  - confidence
  - method
  - user-supplied vs parser-inferred

Unsupported phrases become unresolved requirements instead of invented constraints.

## Indexing

Implemented in:

- `src/engineering_graph_retrieval/indexing.py`

Indexing is built over accepted `EquationModel` nodes plus their connected engineering context:

- equation/model name
- original and normalized equation text
- purpose
- physical meaning
- outputs and target quantities
- inputs, variables, and parameters
- materials
- regimes
- assumptions and other conditions
- implementation steps
- verification summary
- evidence
- source paper and section

Field-specific representations are preserved in `field_texts`; retrieval does not collapse everything into one opaque string internally.

## Score Components And Weights

Implemented in:

- `src/engineering_graph_retrieval/candidate_ranking.py`
- `src/engineering_graph_retrieval/constants.py`

Current ruled weights:

- lexical relevance: `0.28`
- target-quantity match: `0.16`
- input/output match: `0.12`
- material applicability match: `0.12`
- regime match: `0.08`
- operating-condition match: `0.06`
- implementation availability: `0.05`
- evidence completeness: `0.05`
- verification quality: `0.04`
- governance eligibility: `0.02`
- provenance completeness: `0.02`

Each candidate reports:

- total score
- component scores
- matched fields
- unmatched query constraints
- disqualifying conditions
- warnings
- ranking explanation

Verification quality is only one component and does not replace scientific relevance.

## Applicability Reasoning

Implemented in:

- `src/engineering_graph_retrieval/applicability.py`

Applicability classes:

- `applicable`
- `potentially_applicable`
- `not_applicable`
- `insufficient_information`

Current conservative rules:

- explicit incompatible material can disqualify a candidate
- explicit invalidity-condition conflict can disqualify a candidate
- missing material evidence yields `insufficient_information`, not `not_applicable`
- range checks only occur when structured ranges and compatible units are both present
- no automatic unit conversion is performed

Each judgment preserves:

- reasons
- evidence IDs
- missing information
- warnings
- disqualifying conditions

## Support-Subgraph Retrieval

Implemented in:

- `src/engineering_graph_retrieval/subgraph_expansion.py`

The support-subgraph expansion is:

- bounded by node count and depth
- relation-aware
- deterministic
- cycle-safe

Prioritized relations:

1. `HAS_OUTPUT`
2. `HAS_INPUT`
3. `APPLIES_TO_MATERIAL`
4. `REQUIRES_CONDITION`
5. `INVALID_WHEN`
6. `HAS_PROCEDURE`
7. `VERIFIED_BY`
8. `DERIVED_FROM`
9. `LOCATED_IN`
10. `ALTERNATIVE_TO`

This replaces legacy unrestricted one-hop expansion with a more engineering-directed support bundle.

## Support-Bundle Contract

Implemented in:

- `src/engineering_graph_retrieval/result_models.py`
- `src/engineering_graph_retrieval/support_bundle.py`

`EngineeringSupportBundle` includes:

- candidate identity
- equation/model text
- purpose and physical meaning
- inputs, outputs, variables, parameters, and units
- assumptions and conditions
- applicable materials and regimes
- validity and invalidity information
- calibration and implementation details
- numerical considerations
- alternatives
- applicability judgment
- missing information
- verification summary
- governance summary
- evidence
- provenance
- traceability
- score breakdown
- bounded graph nodes and edges

This is the stable Phase 3B1 contract for later Grounded Engineering Answers and the Implementer Agent.

## Retrieval Modes

Supported modes:

- `ENGINEERING_LEXICAL`
- `ENGINEERING_GRAPH`
- `ENGINEERING_HYBRID_RULED`

Recommended current prototype mode:

- `ENGINEERING_HYBRID_RULED`

Why:

- lexical retrieval remains simple and deterministic
- ruled component scoring adds engineering constraints
- bounded support-subgraph assembly provides grounded context

## Read-Only API

Implemented in:

- `src/engineering_graph_retrieval/__init__.py`

Exposed functions:

- `build_engineering_retrieval_index(...)`
- `parse_engineering_query(...)`
- `retrieve_engineering_candidates(...)`
- `evaluate_candidate_applicability(...)`
- `assemble_engineering_support_bundle(...)`
- `retrieve_engineering_knowledge(...)`
- `compare_with_legacy_retrieval(...)`
- `explain_retrieval_result(...)`
- `list_known_pending_matches(...)`
- `load_retrieval_result(...)`
- `run_phase3b1_evaluation_suite(...)`

The API does not mutate the engineering graph.

## Empty Real Graph Behavior

Observed on Thursday, July 23, 2026:

- active accepted real `EquationModel` count: `0`
- real query results with eligible candidates: `0`
- real query results without eligible candidates: `12`

This is expected because the current real Controller outputs remain governed as `HOLD_FOR_MORE_EVIDENCE`.

Real mode therefore returns:

- zero eligible candidates
- a clear warning that no Controller-accepted engineering knowledge is available
- no synthetic fallback

## Synthetic Evaluation

Synthetic evaluation is clearly separated from real retrieval.

Observed on Thursday, July 23, 2026:

- active accepted synthetic `EquationModel` count: `2`
- synthetic queries with results: `11`
- synthetic queries without results: `1`
- the out-of-domain query correctly returned no supported candidate

The synthetic evaluation exercises:

- pressure-model retrieval
- heat-source model retrieval
- required-input retrieval
- material applicability checks
- operating-condition applicability checks
- implementation retrieval
- missing-input questions
- invalidity lookups
- model comparison
- out-of-domain behavior

## Legacy Comparison

Implemented in:

- `src/engineering_graph_retrieval/comparison.py`

The comparison harness is read-only and reports:

- eligible candidate count
- top candidate
- implementation visibility
- verification visibility
- governance visibility
- provenance coverage

Current results:

- real-mode comparison honestly reports zero governed engineering candidates
- synthetic comparison shows richer governance-aware support bundles than the legacy lexical path
- no claim of global superiority is made because the real governed graph is still empty

## Diagnostics

Generated under:

- `outputs/engineering_graph_retrieval/diagnostics/`
- `outputs/engineering_graph_retrieval/review_reports/`

Summary fields include:

- graph version
- active accepted `EquationModel` count
- indexed node and field counts
- query counts
- queries with and without results
- average eligible candidates
- applicability classification counts
- material, regime, and range mismatch detections
- missing-input detections
- support-bundle node and edge averages
- evidence, provenance, traceability, verification, and governance visibility

## Tests

Phase 3B1 suite:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests\engineering_graph_retrieval -p "test_*.py"
```

Exact B1 result:

- `Ran 31 tests`
- `OK`

Other required suites were rerun after implementation and remained green.

## Limitations

- the real governed engineering graph still contains zero accepted scientific equation nodes
- lexical retrieval is still the candidate-generation baseline
- no vector retrieval or learned reranking is implemented
- applicability is only as good as the currently materialized condition structure
- no automatic unit conversion is performed
- no PCST or learned subgraph optimizer is used

## Criteria Required Before Production Integration

Before replacing legacy retrieval or integrating with Streamlit:

- real Controller-accepted engineering knowledge must exist
- applicability and support-bundle quality must be reviewed by the PI
- retrieval comparisons must show acceptable engineering usefulness
- production policies must be defined for pending-match display
- future Grounded Engineering Answer consumers must be validated against this bundle contract

## Future Extension Points

Planned extension points without changing the retrieval-result contract:

- vector candidate generation
- learned reranking
- richer range and unit reasoning
- future Graph-RAG answer assembly
- future multi-agent implementer and reviewer use

## Rollback

Phase 3B1 can be rolled back by deleting only:

- `src/engineering_graph_retrieval/`
- `schemas/engineering_graph_retrieval/`
- `tests/engineering_graph_retrieval/`
- `outputs/engineering_graph_retrieval/`
- `docs/phase3/PHASE3B1_IMPLEMENTATION.md`

Then remove the Phase 3B1 link from `docs/phase3/README.md`.
