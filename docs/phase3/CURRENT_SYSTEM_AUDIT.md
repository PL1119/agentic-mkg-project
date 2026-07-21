# Current System Audit

This audit distinguishes three things:

1. Code-derived findings: confirmed from Python source and tests.
2. Artifact-derived findings: confirmed from files already present under `outputs/`.
3. Documentation-derived findings: described in `prompt.md`, `CODEX_WORKFLOW.md`, and prompt markdown files, but not implemented as Python agent classes.

## 1. Repository Components Inspected

Code inspected:

- `src/config.py`
- `src/pdf_processing.py`
- `src/equation_chunking.py`
- `src/prepare_codex_packets.py`
- `src/agents/extractor_agent.py`
- `src/agents/verifier_agent.py`
- `src/agents/synthesizer_agent.py`
- `src/validate_codex_outputs.py`
- `src/connection_analysis.py`
- `src/generate_codex_graphs.py`
- `src/graph_builder.py`
- `src/tree_graph_builder.py`
- `src/graph_retrieval.py`
- `src/grounded_answer.py`
- `src/llm_client.py`
- `src/ontology.py`
- `app/streamlit_app.py`

Documentation inspected:

- `README.md`
- `prompt.md`
- `CODEX_WORKFLOW.md`
- `prompts/repository_review_agent.md`
- `prompts/packet_preparation_agent.md`
- `prompts/extractor_prompt.md`
- `prompts/verifier_agent.md`
- `prompts/connection_analysis_agent.md`
- `prompts/synthesizer_agent.md`
- `prompts/validation_agent.md`
- `prompts/graph_generation_agent.md`
- `prompts/answer_agent.md`

Tests inspected:

- `tests/test_codex_pipeline.py`
- `tests/test_prepare_codex_packets.py`
- `tests/test_extractor_agent.py`
- `tests/test_equation_chunking.py`
- `tests/test_graph_retrieval.py`
- `tests/test_grounded_answer.py`
- `tests/test_streamlit_app.py`

Artifacts inspected:

- `outputs/texts/papers_text_and_images.json`
- `outputs/math_chunks/*`
- `outputs/codex_packets/*`
- `outputs/codex_extractions/*`
- `outputs/codex_verified/*`
- `outputs/codex_analysis/connection_analysis.json`
- `outputs/codex_synthesized/synthesized_mkg.json`
- `outputs/codex_synthesized/graphs/*`
- `outputs/retrieval/*`
- `outputs/answers/*`

## 2. Important Architectural Boundary

The repository currently contains two overlapping paths:

- Legacy Python pipeline:
  - Entry point: `src/main.py`
  - Uses `src/agents/extractor_agent.py`, `src/agents/verifier_agent.py`, `src/agents/synthesizer_agent.py`
  - Writes legacy outputs under `outputs/extractions/` and `outputs/verified/` in parts of the pipeline
  - Can use `LLM_PROVIDER=mock` via `src/llm_client.py`

- Codex artifact pipeline:
  - Documented entry point: `prompt.md`
  - Deterministic packet preparation in Python via `src/prepare_codex_packets.py`
  - Validation in Python via `src/validate_codex_outputs.py`
  - Graph generation in Python via `src/generate_codex_graphs.py`
  - Core content-generation stages are documented as Codex subagent prompt stages, not Python classes
  - Writes Codex artifacts under `outputs/codex_*`

The current retrieval layer does not read the legacy baseline outputs. It reads the Codex synthesized flat graph artifacts only.

## 3. Data And Artifact Storage

### A. Storage locations and persistence

| Artifact | Location | Persistence |
|---|---|---|
| Source PDFs expected by code | `papers/` via `src/config.py:PAPERS_DIR` | Persisted to disk |
| Reference papers for this design phase | `references/papers/` | Persisted to disk |
| Checked-in sample LPBF PDFs currently present in workspace | `lpbf papers/` | Persisted to disk, but not used by `src/pdf_processing.py` |
| Extracted page text | `outputs/texts/papers_text_and_images.json` | Persisted to disk |
| Page images | `outputs/page_images/<paper_id>/page_###.png` | Persisted to disk |
| Mathematical chunks | `outputs/math_chunks/*.json`, plus `manifest.json` and `diagnostics.json` | Persisted to disk |
| Extractor packets | `outputs/codex_packets/`, `outputs/codex_packets/page_mode/`, `outputs/codex_packets/math_mode/` | Persisted to disk |
| Codex extractor outputs | `outputs/codex_extractions/`, `outputs/codex_extractions/page_mode/`, `outputs/codex_extractions/math_mode/` | Persisted to disk |
| Legacy extractor outputs | `outputs/extractions/` | Persisted to disk |
| Codex verifier outputs | `outputs/codex_verified/` | Persisted to disk |
| Legacy verifier outputs | `outputs/verified/` | Persisted to disk |
| Synthesis outputs | `outputs/codex_synthesized/synthesized_mkg.json` | Persisted to disk |
| Flat graph | `outputs/codex_synthesized/graphs/flat_agentic_mkg.{graphml,html,png}`, plus nodes/edges CSV | Persisted to disk |
| Hierarchical graph | `outputs/codex_synthesized/graphs/tree_agentic_mkg.{graphml,html,png}`, plus nodes/edges CSV | Persisted to disk |
| Graph retrieval artifacts | `outputs/retrieval/*.json`, optional `*.html` | Persisted to disk |
| Grounded answer artifacts | `outputs/answers/*.json` | Persisted to disk |
| Cross-paper analysis | `outputs/codex_analysis/connection_analysis.json` | Persisted to disk |
| Embeddings side artifacts | `outputs/embeddings/equation_embeddings.json`, `equation_similarity_edges.csv` | Persisted to disk |
| Diagnostics | `outputs/math_chunks/diagnostics.json`, `outputs/codex_packets/*/diagnostics.json`, `outputs/codex_extractions/*/diagnostics.json` | Persisted to disk |
| Tests | `tests/` | Persisted to disk |

### B. Runtime-only or reconstructed data

- In-memory `networkx.MultiDiGraph` for flat retrieval:
  - Reconstructed at runtime from `flat_agentic_mkg_nodes.csv` and `flat_agentic_mkg_edges.csv` in `src.graph_retrieval.load_synthesized_graph_data`.
- In-memory equation detail lookup:
  - Reconstructed at runtime from `outputs/codex_synthesized/synthesized_mkg.json` in `src.graph_retrieval.load_equation_details`.
- Retrieval TF-IDF matrix and query vector:
  - Built per query in `src.graph_retrieval.retrieve_graph_matches`.
- Grounded answer node index, edge index, support sets:
  - Built per query in `src.grounded_answer.py`.

## 4. Current Graph Data Structures

### A. Graph libraries and graph types

Code-derived findings:

- Flat graph:
  - Implemented with `networkx.MultiDiGraph` in `src.graph_builder.build_flat_graph`.
  - Directed.
  - Multi-edge capable.
  - Flat entity-triple graph.

- Hierarchical graph:
  - Implemented with `networkx.DiGraph` in `src.tree_graph_builder.build_tree_graph`.
  - Directed.
  - Intended to be an arborescence when built from explicit hierarchy.
  - `tests/test_codex_pipeline.py` asserts `nx.is_arborescence(graph)` for the explicit hierarchy path.

There are therefore multiple graph representations, not one single graph:

- Flat retrieval graph.
- Hierarchical tree graph.
- JSON hierarchy inside synthesized artifact.

### B. Serialization formats

Persisted formats:

- Flat graph:
  - GraphML: `flat_agentic_mkg.graphml`
  - CSV nodes: `flat_agentic_mkg_nodes.csv`
  - CSV edges: `flat_agentic_mkg_edges.csv`
  - HTML and PNG visualizations

- Tree graph:
  - GraphML: `tree_agentic_mkg.graphml`
  - CSV nodes: `tree_agentic_mkg_nodes.csv`
  - CSV edges: `tree_agentic_mkg_edges.csv`
  - HTML and PNG visualizations

- Synthesis source of truth for semantic detail:
  - JSON: `outputs/codex_synthesized/synthesized_mkg.json`

### C. Node data structure

Flat graph nodes, from `src.graph_builder.build_flat_graph`, contain at least:

- `type`
- `label`
- `display_label`
- `node_name`
- `internal_id`
- `description`
- `papers`
- `pages`
- `detail_panel_html`
- `title`

Equation/model nodes additionally include:

- `paper_id`
- `page`
- `section_id`
- `section_name`
- `latex`

Observed current flat node CSV columns:

- `id`
- `node`
- `display_label`
- `type`
- `label`
- `node_name`
- `internal_id`
- `description`
- `papers`
- `pages`
- `detail_panel_html`
- `paper_id`
- `page`
- `section_id`
- `section_name`
- `latex`
- `title`

### D. Edge data structure

Flat graph edges, from `src.graph_builder.build_flat_graph`, contain:

- `relation`
- `evidence`
- `confidence`
- `paper_ids`
- `pages`
- `title`

Observed current flat edge CSV columns:

- `source`
- `target`
- `relation`
- `evidence`
- `confidence`
- `paper_ids`
- `pages`
- `title`

There is no explicit stored edge ID in the flat graph CSV or GraphML export code.

### E. Equation representation

The current production retrieval layer gets equation semantics from the synthesized hierarchy JSON, not from a standalone equation table.

Observed hierarchy equation fields:

- `id`
- `equation_name`
- `type`
- `page`
- `inputs`
- `outputs`
- `assumptions`
- `phenomena`
- `evidence`

The code also supports optional:

- `latex`
- `equation_text`
- `computes`

Current limitations:

- No normalized equation form.
- No explicit units table.
- No explicit parameter table.
- No explicit applicability regime table.
- No explicit verification status per equation node in the retrieval graph.

### F. Evidence representation

Current evidence is lightweight and mostly textual:

- Triple-level `evidence` strings in flat graph edges.
- Equation-level `evidence` list in hierarchy equations.
- Retrieval preserves evidence into `matches`, `subgraph.edges`, and grounded answers.

There is no structured evidence object with evidence type, confidence rationale, extraction method, or citation span offsets.

### G. Provenance representation

Current provenance is mainly:

- `paper_id`
- `page`
- `section_id`
- `section_name`
- list-style `paper_ids`
- list-style `pages`

Math chunk mode preserves more source detail in packets and extraction evidence:

- `chunk_id`
- `source_file`
- `image_path`
- `source_provenance`

However, that richer chunk provenance is not carried into the flat graph schema in a normalized way.

### H. Node ID generation and deduplication

Code-derived findings:

- Generic name normalization uses lowercase underscore normalization in:
  - `src/agents/extractor_agent.normalize_name`
  - `src/agents/synthesizer_agent.normalize_name`
- Rule-based extractor generates equation IDs like `paper_01_eq_001`.
- Tree graph generates path-based synthetic structural node IDs such as:
  - `paper::paper_01::section::methods::page::2::equation::paper_01_eq_001`

Deduplication behavior:

- `src.agents.extractor_agent.rule_based_fallback_extract` deduplicates entities and triples in memory with `entity_seen` and `triple_seen`.
- `src.connection_analysis.merge_connections_into_synthesized` prevents duplicate cross-paper triple insertion by `(source, target, relation)`.
- `src.graph_retrieval._dedupe_edge_records` deduplicates retrieval edge records for output only.
- There is no global persistent canonicalization service for scientifically equivalent equations or entities across versions.

### I. Graph loading behavior

`src.graph_retrieval.load_synthesized_graph_data`:

1. Reads `flat_agentic_mkg_nodes.csv` with pandas.
2. Reads `flat_agentic_mkg_edges.csv` with pandas.
3. Reconstructs an in-memory `networkx.MultiDiGraph`.
4. Parses semicolon-delimited `paper_ids` and `pages` fields into Python lists.
5. Loads separate equation details from `outputs/codex_synthesized/synthesized_mkg.json`.
6. Returns `(graph, details)` to retrieval.

Important consequence:

- Retrieval depends on both CSV graph artifacts and the synthesized hierarchy JSON.
- The CSV graph alone is not the full retrieval knowledge source.

## 5. Current RAG Implementation

### A. Exact storage location

Current retrieval reads from:

- `outputs/codex_synthesized/graphs/flat_agentic_mkg_nodes.csv`
- `outputs/codex_synthesized/graphs/flat_agentic_mkg_edges.csv`
- `outputs/codex_synthesized/synthesized_mkg.json`

Code constants:

- `src.graph_retrieval.DEFAULT_GRAPH_DIR`
- `src.graph_retrieval.DEFAULT_SYNTHESIZED_PATH`
- `src.graph_retrieval.DEFAULT_NODES_PATH`
- `src.graph_retrieval.DEFAULT_EDGES_PATH`

### B. Exact retrieval data structure

The implemented retrieval structure is:

- A flat directed multi-graph in `networkx.MultiDiGraph`.
- Node/edge source artifacts loaded from CSV.
- Equation detail enrichment loaded from synthesized hierarchy JSON.
- A per-query TF-IDF lexical index built over concatenated node text fields.

This is not a vector database, not GraphML traversal, and not embedding retrieval.

### C. Exact retrieval algorithm

Code-derived algorithm from `src.graph_retrieval.retrieve_graph_matches`:

1. Load flat graph CSVs into `networkx.MultiDiGraph`.
2. Load equation metadata from synthesized hierarchy JSON.
3. Build one text record per node using:
   - display labels
   - node name
   - type
   - description
   - LaTeX/equation text
   - paper and section provenance
   - inputs/outputs/assumptions/phenomena/evidence
4. Fit `sklearn.feature_extraction.text.TfidfVectorizer(stop_words="english", ngram_range=(1, 2))` on the node records.
5. Transform the query with the same TF-IDF vectorizer.
6. Compute cosine similarity with `sklearn.metrics.pairwise.cosine_similarity`.
7. If the query looks model-oriented, multiply scores:
   - Equation/Model nodes by `1.35`
   - other node types by `0.9`
8. Keep only positive-score matches.
9. Rank descending by score.
10. Return top `k` nodes.
11. Expand each top node by one graph hop using incident in/out edges.
12. Build a retrieved subgraph from the top nodes plus their connected neighbors.

The retrieval method name emitted in result JSON is:

- `retrieval_method: "tfidf_cosine"`

### D. What is and is not used

Used:

- JSON hierarchy for equation detail enrichment.
- CSV node/edge graph artifacts.
- TF-IDF lexical weighting.
- Cosine similarity.
- One-hop graph expansion.

Not used:

- Embedding model for retrieval.
- Vector database.
- ANN index.
- Graph neural retrieval scoring.
- Graph traversal search beyond one-hop expansion from selected nodes.
- Learned reranker.
- Hybrid lexical plus embedding scoring.

### E. Exact user-question entry points

Current query entry points:

- CLI:
  - `python -m src.graph_retrieval --query "..."`
  - implemented in `src.graph_retrieval.run_cli`
- Streamlit UI:
  - `app.streamlit_app.run_search`
  - calls `retrieve_graph_matches(query, top_k)`
  - then `generate_and_write_grounded_answer(result)`

### F. Candidate selection, ranking, retrieved unit, and serialization

Candidate unit:

- Node in the flat graph.

Selected directly by ranking:

- Nodes.

Expanded afterward:

- One-hop neighbors and connecting edges.

Returned artifact structure:

- `matches`: ranked node-centric results
- `subgraph.nodes`
- `subgraph.edges`

No path ranking is performed. No multi-hop path scoring is performed. No connected-component optimization is performed.

### G. Context passed to grounded answer generator

The grounded answer layer consumes retrieval JSON only:

- `src.grounded_answer.generate_grounded_answer`

It uses only:

- retrieved equation/model nodes
- retrieved neighbor nodes
- retrieved subgraph edges
- retrieved metadata

It does not call an LLM and does not reopen the graph artifacts independently.

### H. Provenance in final answer

The grounded answer preserves:

- `paper_id`
- `page`
- `section`
- `node_id`
- evidence texts
- supporting source-relation-target-evidence edge signatures

Validation checks in `src.grounded_answer.validate_grounded_answer` ensure that cited equations, edges, and provenance all match the retrieval result exactly.

## 6. Current Agent Pipeline

### A. Python-implemented legacy agents

#### Extractor

- File: `src/agents/extractor_agent.py`
- Entry points:
  - `run_extractor`
  - `run_packet_directory`
- Input:
  - extractor packet JSON or a paper dict
- Output:
  - extraction JSON with `paper_id`, `markdown`, `sections`, `equations`, `entities`, `triples`
- Deterministic or LLM:
  - deterministic fallback when `LLM_PROVIDER=mock`
  - OpenAI pathway exists via `LLMClient.complete_json_with_images`
- Validation:
  - `run_packet_directory` validates with `validate_document(..., "extraction.schema.json", ...)`
- Retry behavior:
  - no automatic retry loop in Python implementation
- Failure behavior:
  - exceptions are caught per packet in `run_packet_directory` and recorded in diagnostics
- Artifact location:
  - default Codex output path for packet-driven use: `outputs/codex_extractions/...`
- Downstream consumer:
  - verifier packet generation or legacy verifier

#### Verifier

- File: `src/agents/verifier_agent.py`
- Entry point: `run_verifier`
- Input:
  - `paper_id`
  - extraction dict
- Output:
  - legacy verifier result with `corrected_markdown`, `verified_equations`, `verified_triples`, `report`
- Deterministic or LLM:
  - deterministic fallback when `LLM_PROVIDER=mock`
  - OpenAI pathway exists via `LLMClient.complete_json`
- Validation:
  - no in-function validation call
- Retry behavior:
  - none
- Failure behavior:
  - exception propagates
- Artifact location:
  - `outputs/verified/<paper_id>_verified.json`
- Downstream consumer:
  - legacy synthesizer

Important mismatch:

- This Python verifier does not emit the `verification.schema.json` shape used by the Codex workflow.
- The Codex schema expects `paper_id`, `verified_extraction`, `issues`, `report`.
- The saved Codex artifacts in `outputs/codex_verified/` do follow that schema.

#### Synthesizer

- File: `src/agents/synthesizer_agent.py`
- Entry point: `run_synthesizer`
- Input:
  - list of verified outputs
  - optional connection analysis
- Output:
  - synthesized entity/triple JSON
- Deterministic or LLM:
  - deterministic fallback when `LLM_PROVIDER=mock`
  - OpenAI pathway exists via `LLMClient.complete_json`
- Validation:
  - no in-function validation call
- Retry behavior:
  - none
- Failure behavior:
  - exception propagates
- Artifact location:
  - `outputs/codex_synthesized/synthesized_mkg.json`
- Downstream consumer:
  - graph generation

Important mismatch:

- The rule-based Python synthesizer only constructs flat `entities` and `triples`.
- The current Codex synthesized schema and current artifact also require `hierarchy`.
- Therefore the checked-in synthesized artifact is richer than the minimal Python fallback path.

### B. Python-implemented deterministic workflow utilities

These are implemented code components, not LLM agents:

- PDF/page processor:
  - `src.pdf_processing.process_all_papers`
- Math chunk builder:
  - `src.equation_chunking.write_chunk_artifacts`
- Packet preparation:
  - `src.prepare_codex_packets.*`
- Validator:
  - `src.validate_codex_outputs.validate_stage`
- Cross-paper analysis helper:
  - `src.connection_analysis.*`
- Graph generation:
  - `src.generate_codex_graphs.main`
- Retrieval:
  - `src.graph_retrieval.retrieve_graph_matches`
- Grounded answer:
  - `src.grounded_answer.generate_grounded_answer`

### C. Documented Codex subagents

Documentation-derived only:

- Repository review subagent
- Packet preparation subagent
- Extraction subagent
- Verification subagent
- Analysis subagent
- Synthesis subagent
- Validation subagent
- Graph generation subagent

These are described in:

- `prompt.md`
- `CODEX_WORKFLOW.md`
- prompt markdown files in `prompts/`

They are not implemented as Python classes with persistent internal state. They are workflow contracts for Codex orchestration.

## 7. Confirmed Current Behavior vs Documentation-Only Behavior

Confirmed by code:

- PDF discovery expects `papers/*.pdf`
- Page text/image extraction uses PyMuPDF
- Math chunk extraction exists and writes manifests/diagnostics
- Deterministic packet preparation exists
- Flat graph generation uses `networkx.MultiDiGraph`
- Tree graph generation uses `networkx.DiGraph`
- Retrieval is TF-IDF cosine over node text, with one-hop expansion
- Grounded answers are deterministic post-retrieval summaries

Documented but not fully implemented in Python agent code:

- Codex-stage independent verification writing `verified_extraction`
- Codex-stage synthesis preserving explicit hierarchy while using separate subagents
- Stage-by-stage retry loops driven by validator feedback

## 8. Most Important Audit Findings

1. The current retrieval layer is not generic "Graph-RAG" in the paper sense.
   - It is a deterministic TF-IDF lexical retriever over a flat NetworkX multi-digraph built from CSV, followed by one-hop expansion and optional deterministic grounded-answer post-processing.

2. The repository has a legacy/mock Python path and a richer Codex artifact path.
   - The design of Phase 3 should extend the Codex artifact path, not the legacy mock verifier contract.

3. Scientific provenance is present but shallow.
   - Current graph nodes and edges carry paper/page/section provenance, but not structured applicability, units, parameter semantics, verification status, contradiction status, or lifecycle state.

4. There is no controlled graph-update layer today.
   - New knowledge is synthesized directly into artifacts, not proposed, reviewed, versioned, and auditable as graph-update transactions.

5. The current retrieval unit is a node, not an equation record with applicability semantics.
   - This is the main obstacle to the PI's "what, how, why, and when" requirement.
