# PROJECT_SYSTEM_OVERVIEW

Prepared from static repository inspection and a non-destructive test run on Wednesday, July 29, 2026. Updated on Wednesday, July 29, 2026 after enforcing human-only approval for the real recoil-pressure governed path and extending the governed review workflow to multiple concurrent real candidates.

# 1. Executive Summary

The repository currently contains two overlapping systems:

- a legacy mathematical-knowledge-graph pipeline that starts from local PDFs, produces extracted JSON artifacts, synthesizes a flat and hierarchical graph, and supports deterministic TF-IDF retrieval plus a deterministic grounded-answer layer;
- a newer governed engineering-knowledge stack that converts reviewed records into typed graph artifacts, retrieves only human-approved governed models, and assembles deterministic engineering answers, but currently has no approved real graph content materialized.

Repository evidence shows that the project addresses scientific-model extraction and retrieval for additive-manufacturing / LPBF literature, especially equations, model inputs/outputs, assumptions, applicability, and provenance. Evidence appears in `src/pdf_processing.py`, `src/prepare_codex_packets.py`, `src/graph_builder.py`, `src/graph_retrieval.py`, `src/engineering_graph_retrieval/retrieval.py`, and committed output artifacts under `outputs/`.

Implemented major capabilities:

- PDF-to-page-text-and-image ingestion in `src/pdf_processing.py`
- deterministic packet generation for Codex-assisted extraction/verification/synthesis in `src/prepare_codex_packets.py`
- a heuristic no-API extractor fallback in `src/agents/extractor_agent.py`
- schema validation in `src/validate_codex_outputs.py`
- deterministic flat and hierarchical graph export in `src/graph_builder.py`, `src/tree_graph_builder.py`, and `src/generate_codex_graphs.py`
- legacy TF-IDF retrieval over the flat MKG in `src/graph_retrieval.py`
- deterministic grounded answer generation over legacy retrieval results in `src/grounded_answer.py`
- a three-mode Streamlit UI in `app/streamlit_app.py`
- an offline governed engineering pipeline from builder through approval and implementation-verification prototypes in `src/engineering_knowledge_builder/`, `src/engineering_knowledge_verifier/`, `src/engineering_knowledge_controller/`, `src/engineering_knowledge_graph/`, `src/engineering_graph_retrieval/`, `src/grounded_engineering_answer/`, `src/engineering_implementer/`, `src/engineering_implementation_verifier/`, and `src/engineering_knowledge_approval/`

Not yet implemented or not confirmed as working end to end:

- automatic autonomous Codex execution from PDFs to final graph without human copy/paste or manual agent execution; `prompt.md` and `CODEX_WORKFLOW.md` describe this workflow, but the repository code does not itself spawn Codex subagents
- arbitrary user PDF upload through the current app; the current Streamlit UI reads existing local artifacts rather than ingesting uploaded files
- real governed question answering from approved models; `outputs/engineering_knowledge_graph/diagnostics/real_controller_run_summary.json` reports `accepted: 0` and `graph_versions_created: []`
- LLM-backed runtime behavior by default; `src/llm_client.py` defaults to `LLM_PROVIDER=mock`

Overall maturity:

- legacy MKG path: implemented, artifact-backed, and tested, but partly heuristic and partly dependent on manual/Codex workflows
- governed engineering path: substantial deterministic architecture and tests, but current real data state is still awaiting explicit human approval, so the user-facing governed assistant mostly abstains

Best current description, based on code and artifacts:

- the repository is a combination of an equation extraction pipeline, a mathematical knowledge graph platform, a staged multi-agent workflow, a retrieval system, and a partially realized engineering assistant
- it is not yet a fully automatic or fully autonomous research assistant
- the repository currently contains three real governed-review-ready candidates packaged for explicit human review: temperature-dependent recoil pressure, effective absorptivity model, and porosity response surface
- none of those three real candidates is currently approved or materialized

# 2. Current User-Facing System

## 2.1 Streamlit application

Primary UI entry point:

- launch command: `.\.venv\Scripts\streamlit.exe run app\streamlit_app.py`
- file: `app/streamlit_app.py`
- title: `Graph Retrieval Explorer`

The UI is a three-mode application selected by a radio control in `app/streamlit_app.py` using labels from `app/streamlit_components/mode_selector.py`:

- `Legacy MKG Search`
- `Governed Engineering Assistant`
- `Human Review Workbench`

There are no multiple pages; the interface is a single page with a top-level mode switch.

## 2.1.1 Architecture history

- Wednesday, July 29, 2026: the repository moved from a dual-mode Streamlit UI to a three-mode UI by adding a dedicated `Human Review Workbench` while preserving the existing legacy and governed query modes.

## 2.2 Legacy MKG Search

Evidence:

- mode label and description: `app/streamlit_components/mode_selector.py`
- rendering and controls: `_render_legacy_view()` in `app/streamlit_app.py`

Launch behavior:

- available immediately when the app loads
- uses the same app entry point, no separate page

Controls:

- `Query` text input
- `Top-k` slider from 1 to 10, default 5
- `Search Legacy MKG` button

Runtime behavior:

- `run_search()` in `app/streamlit_app.py` calls `src.graph_retrieval.retrieve_graph_matches()`
- then calls `src.grounded_answer.generate_and_write_grounded_answer()`
- then writes retrieval JSON/HTML through `src.graph_retrieval.write_retrieval_outputs()`

Outputs:

- retrieval JSON under `outputs/retrieval/`
- retrieval HTML under `outputs/retrieval/` when HTML is requested
- grounded answer JSON under `outputs/answers/`
- interactive subgraph displayed from the saved HTML

Stored output example:

- `outputs/retrieval/how_is_recoil_pressure_modeled_top5.json`
- `outputs/answers/how_is_recoil_pressure_modeled_answer.json`

What it actually returns:

- ranked retrieved matches
- a deterministic natural-language answer assembled only from retrieved nodes/edges
- interactive subgraph HTML
- raw retrieval JSON

It does generate natural-language answers, but these are deterministic summaries, not LLM-generated prose. Evidence: `src/grounded_answer.py`.

Runtime dependencies:

- no LLM required in the normal legacy path
- no external API is called by `src/graph_retrieval.py` or `src/grounded_answer.py`

Error behavior:

- empty query shows `Please enter a query before searching.` in `_render_legacy_view()`
- no matches shows `No matches returned for this query.`
- retrieval code raises `ValueError` if `query` is empty or `top_k < 1` in `src/graph_retrieval.py`

## 2.3 Governed Engineering Assistant

Evidence:

- UI controls: `_render_governed_view()` in `app/streamlit_app.py`
- orchestration: `app/streamlit_engineering.py`

Controls:

- `Engineering question`
- optional `material`
- optional `operating temperature or condition`
- optional `known inputs`
- `Requested task type` select box
- `Include implementation guidance` checkbox
- `Compare multiple governed models when available` checkbox
- `Maximum models to discuss` slider
- `Show pending knowledge as informational leads` checkbox
- `Maximum pending candidates to display` slider
- `Optional pending-status filter` select box
- `Run Governed Engineering Query` button

Runtime behavior:

- `execute_governed_query()` builds a structured engineering query
- loads the governed engineering graph from `outputs/engineering_knowledge_graph` via `src.engineering_knowledge_graph.serialization.load_current_engineering_graph()`
- runs retrieval via `src.engineering_graph_retrieval.retrieve_engineering_knowledge()`
- builds a validated answer via `src.grounded_engineering_answer.build_grounded_engineering_answer()`
- optionally compares against legacy retrieval and legacy answer
- writes streamlit-session artifacts into isolated folders:
  - `outputs/engineering_graph_retrieval/streamlit_sessions/`
  - `outputs/grounded_engineering_answer/streamlit_sessions/`
  - `outputs/governed_transparency/streamlit_sessions/`

Current real behavior:

- real governed graph currently has zero approved materialized models, according to `outputs/engineering_knowledge_graph/diagnostics/real_controller_run_summary.json`
- streamlit sample result `outputs/engineering_graph_retrieval/streamlit_sessions/results/engr_result_7969f94d81c9_how_should_recoil_pressure_be_modeled.json` shows `eligible_candidate_count: 0`
- paired answer `outputs/grounded_engineering_answer/streamlit_sessions/answers/engr_answer_3a7f3fe21246_how_should_recoil_pressure_be_modeled.json` shows `outcome: "NO_APPROVED_KNOWLEDGE"`

So the current governed assistant is a real retrieval-and-answer code path, but on real repository data it currently abstains rather than answering from approved knowledge.

## 2.3.1 Human Review Workbench

Evidence:

- mode label and description: `app/streamlit_components/mode_selector.py`
- rendering: `app/streamlit_review_workbench.py`
- backend decision helpers: `src/engineering_knowledge_approval/review_workbench.py`

Purpose:

- browse repository-backed pending governed review candidates without mutating artifacts
- inspect mathematical content, evidence, provenance, and controller guidance
- submit only explicit human decisions through the existing approval workflow

Current real behavior on Wednesday, July 29, 2026:

- queue entries discovered from repository approval artifacts: 3
- pending human review: 3
- approved real decisions: 0
- rejected real decisions: 0
- revision-requested real decisions: 0
- materialized real models: 0

Guardrails:

- reviewer name and role are not prefilled
- automated reviewer identities are rejected
- confirmation is required before submission
- browsing the workbench alone does not write decision artifacts
- duplicate active decisions for the same candidate are rejected
- every submission attempt appends an audit event under `outputs/engineering_knowledge_approval/real_review/audit/`

Pending-knowledge behavior:

- when no approved models exist and `show_pending_knowledge` is enabled, the assistant can display pending items as informational leads
- pending records are not promoted into the answer
- evidence: `_select_pending_candidates()` in `app/streamlit_engineering.py` and `_render_pending_candidate_section()` in `app/streamlit_app.py`

Natural-language answer behavior:

- yes, it produces natural-language answer summaries through `src/grounded_engineering_answer/answer_builder.py`
- however, with current real data state those summaries usually explain abstention rather than recommend an approved model

LLM/API behavior at runtime:

- normal governed runtime is deterministic and local
- no external API calls occur in `app/streamlit_engineering.py`, `src/engineering_graph_retrieval/`, or `src/grounded_engineering_answer/`
- future prompt-based answering is documented, but not required for the current app path

Error behavior:

- `GovernedQueryExecutionError` wraps graph-loading, retrieval, and answer-generation failures in `app/streamlit_engineering.py`
- invalid graph snapshots can cause load failures; tests exercise defensive handling

## 2.4 Current Graph Retrieval Explorer homepage

The homepage is the single Streamlit screen in `app/streamlit_app.py`:

- title: `Graph Retrieval Explorer`
- description: `A local interface for the legacy flat MKG search path and the governed engineering retrieval-and-answer path.`
- top-level mode radio
- no PDF upload widget
- no database connection UI

## 2.5 Top-k control

The `Top-k` control exists only in legacy mode:

- implemented in `_render_legacy_view()` as `st.slider("Top-k", min_value=1, max_value=10, value=5, step=1, key="legacy_top_k_input")`
- passed into `retrieve_graph_matches(query, top_k=top_k)` in `app/streamlit_app.py`

The governed mode does not use this same control. Instead it uses `maximum_models` and retrieval query settings from `src/engineering_graph_retrieval/query_understanding.py`.

## 2.6 Where retrieval outputs are stored

Legacy:

- JSON and HTML under `outputs/retrieval/`
- answer JSON under `outputs/answers/`

Governed:

- retrieval sessions under `outputs/engineering_graph_retrieval/streamlit_sessions/`
- answers under `outputs/grounded_engineering_answer/streamlit_sessions/`
- transparency artifacts under `outputs/governed_transparency/streamlit_sessions/`

## 2.7 Other user-facing interfaces

User-facing command-line interfaces exist, but they are developer/researcher interfaces rather than end-user UIs:

- `python src/main.py` or `python -m src.main` for the legacy/mock/API pipeline
- `python -m src.prepare_codex_packets ...`
- `python -m src.validate_codex_outputs ...`
- `python -m src.generate_codex_graphs`
- `python -m src.graph_retrieval --query ...`
- multiple Phase 3 prototype/evaluation CLIs under `src/engineering_*`

# 3. Complete Repository Map

## 3.1 High-level tree

```text
app/
  streamlit_app.py
  streamlit_engineering.py
  streamlit_components/
docs/
  phase3/
outputs/
  answers/
  codex_analysis/
  codex_extractions/
  codex_packets/
  codex_synthesized/
  codex_verified/
  engineering_graph_retrieval/
  engineering_implementation_verifier/
  engineering_implementer/
  engineering_knowledge_approval/
  engineering_knowledge_builder_prototype/
  engineering_knowledge_controller_prototype/
  engineering_knowledge_graph/
  engineering_knowledge_promotion/
  engineering_knowledge_repair/
  governed_transparency/
  grounded_engineering_answer/
  math_chunks/
  page_images/
  retrieval/
  texts/
prompts/
  *.md
  grounded_engineering_answer/
  engineering_knowledge_builder/
  engineering_knowledge_verifier/
  engineering_implementer/
  engineering_implementation_verifier/
schemas/
  *.schema.json
  engineering_*/
src/
  agents/
  engineering_graph_retrieval/
  engineering_implementation_verifier/
  engineering_implementer/
  engineering_knowledge/
  engineering_knowledge_approval/
  engineering_knowledge_builder/
  engineering_knowledge_controller/
  engineering_knowledge_graph/
  engineering_knowledge_promotion/
  engineering_knowledge_repair/
  engineering_knowledge_verifier/
  governed_transparency/
  grounded_engineering_answer/
  config.py
  pdf_processing.py
  prepare_codex_packets.py
  validate_codex_outputs.py
  graph_builder.py
  tree_graph_builder.py
  visualization.py
  graph_retrieval.py
  grounded_answer.py
  equation_chunking.py
  generate_codex_graphs.py
  generate_connection_analysis.py
  main.py
tests/
  root tests
  engineering_*/
  grounded_engineering_answer/
  governed_transparency/
  streamlit_phase3/
```

## 3.2 Major modules and current status

### Core legacy pipeline

| Path | Purpose | Main functions/classes | Inputs | Outputs | Direct dependencies | Called by | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `src/config.py` | Path constants and runtime config | constants only | env vars | folder creation and constants | `dotenv`, `os`, `pathlib` | most modules | Active |
| `src/pdf_processing.py` | PDF discovery, text extraction, page PNG rendering | `discover_papers`, `extract_text_and_images_from_pdf`, `process_all_papers` | `papers/*.pdf` | `outputs/texts/papers_text_and_images.json`, `outputs/page_images/...` | `fitz`, `tqdm`, `config` | `src/main.py`, `src.prepare_codex_packets` | Active |
| `src/prepare_codex_packets.py` | Builds deterministic Codex packets | `prepare_extractor_packets`, `prepare_verifier_packets`, `prepare_analysis_packet`, `prepare_synthesizer_packet` | source cache, chunk manifests, prior stage outputs | `outputs/codex_packets/...` | `pdf_processing`, `config` | manual CLI / Codex workflow | Active |
| `src/validate_codex_outputs.py` | Schema and ontology validation | `validate_document`, `validate_stage`, `_schema_errors` | stage JSON artifacts | validation errors / exit code | `ontology`, `schemas/` | `generate_codex_graphs`, workflow CLIs, tests | Active |
| `src/generate_connection_analysis.py` | Builds cross-paper analysis artifact | `main` | `outputs/codex_verified/*_verified.json` | `outputs/codex_analysis/connection_analysis.json` | `connection_analysis` | manual CLI | Active |
| `src/connection_analysis.py` | Cross-paper link heuristics and merge helper | `build_connection_analysis`, `merge_connections_into_synthesized` | verified documents, synthesized graph | analysis artifact or merged triples | `re`, `json` | `generate_connection_analysis.py`, `generate_codex_graphs.py`, `synthesizer_agent.py` | Active |
| `src/generate_codex_graphs.py` | Validates synthesis and exports graphs | `main`, `enrich_synthesized_equations` | synthesized JSON, verified artifacts, optional analysis artifact | graph CSV/GraphML/PNG/HTML | `graph_builder`, `tree_graph_builder`, `visualization` | manual CLI | Active |
| `src/graph_builder.py` | Builds flat MKG | `build_flat_graph`, `save_graph`, `build_and_save_flat_graph` | synthesized JSON | flat graph CSV/GraphML | `networkx`, `pandas` | `generate_codex_graphs.py`, `src/main.py`, tests | Active |
| `src/tree_graph_builder.py` | Builds hierarchical MKG | `build_tree_graph`, `build_explicit_tree_graph`, `build_and_save_tree_graph` | synthesized JSON | tree graph CSV/GraphML | `networkx`, `pandas`, `ontology` | `generate_codex_graphs.py`, `src/main.py`, tests | Active |
| `src/visualization.py` | Writes static PNG and interactive HTML graph visualizations | `draw_static`, `draw_interactive`, `visualize_graphs` | networkx graphs | PNG and HTML | `matplotlib`, `pyvis` | `generate_codex_graphs.py`, `src/main.py`, tests | Active |
| `src/graph_retrieval.py` | Legacy flat-graph retrieval | `retrieve_graph_matches`, `write_retrieval_outputs`, `run_cli` | flat graph CSVs, synthesized JSON, query | retrieval JSON, optional HTML | `networkx`, `pandas`, `sklearn` | Streamlit legacy mode, CLI, comparison code, tests | Active |
| `src/grounded_answer.py` | Deterministic grounded answer over legacy retrieval results | `generate_grounded_answer`, `validate_grounded_answer`, `generate_and_write_grounded_answer` | retrieval result JSON/dict | answer JSON | `schemas/answer.schema.json`, `validate_codex_outputs` | Streamlit legacy mode, comparisons, tests | Active |
| `src/equation_chunking.py` | Phase 2A chunk builder for focused mathematical units | `write_chunk_artifacts`, many heuristics | source text cache, optional synthesized hierarchy | `outputs/math_chunks/*.json`, manifest, diagnostics | regex heuristics, `validate_codex_outputs` | packet prep and tests | Active |

### Legacy orchestration / API path

| Path | Notes | Status |
| --- | --- | --- |
| `src/main.py` | Sequential pipeline calling PDF processing, extractor, verifier, synthesizer, graph builders, visualization, embeddings | Legacy baseline; not the current Streamlit path |
| `src/llm_client.py` | Wraps `mock` and optional OpenAI `responses` / embeddings APIs | Active utility, but defaults to mock |
| `src/agents/extractor_agent.py` | Supports rule-based fallback plus optional image-aware LLM extraction | Active for legacy/mock CLI and some tests |
| `src/agents/verifier_agent.py` | Older verifier module using `config` imports and `verifier_prompt.md` filename | Legacy/drifted; inconsistent with current prompt names and current verification schema |
| `src/agents/synthesizer_agent.py` | Older synthesizer module that can merge connections into a simpler synthesized structure | Legacy/drifted; does not match full current governed stack |
| `src/embeddings.py` | Optional embedding path from `src/main.py` | Experimental/legacy relative to current retrieval UI |

### Streamlit app

| Path | Purpose | Status |
| --- | --- | --- |
| `app/streamlit_app.py` | Main UI, dual legacy/governed modes | Active |
| `app/streamlit_engineering.py` | Governed-mode orchestration and artifact writing | Active |
| `app/streamlit_components/*` | Mode labels, form state, answer rendering, pending candidate rendering, traceability/provenance/status helpers | Active |

### Governed engineering stack

The following packages are active, deterministic, and heavily tested, but many are prototype/evaluation oriented:

- `src/engineering_knowledge/`: typed record models, IDs, serialization, validation
- `src/engineering_knowledge_builder/`: offline builder prototype from source packets to candidate engineering records and update proposals
- `src/engineering_knowledge_verifier/`: deterministic review of builder outputs
- `src/engineering_knowledge_controller/`: deterministic gating rules for review outcomes
- `src/engineering_knowledge_graph/`: typed graph materialization, pending/rejected storage, change plans, versioning, serialization
- `src/engineering_graph_retrieval/`: governed retrieval indexing, ranking, support bundles, diagnostics, comparisons
- `src/grounded_engineering_answer/`: deterministic grounded engineering answer generation
- `src/governed_transparency/`: pending-candidate loading and ranking for abstaining UI mode
- `src/engineering_implementer/`: deterministic implementation proposal generation from governed retrieval outputs
- `src/engineering_implementation_verifier/`: deterministic verification of implementation proposals
- `src/engineering_knowledge_approval/`: human approval workflow and synthetic promotion evaluation
- `src/engineering_knowledge_promotion/` and `src/engineering_knowledge_repair/`: supporting review/promotion/repair flows used by later-phase workflows and tests

### Documentation and prompt assets

- `README.md`, `prompt.md`, `CODEX_WORKFLOW.md`: active workflow docs, though they mix current behavior and intended process
- `prompts/*.md`: active prompt contracts for Codex/manual stages and future no-API agent compatibility
- `docs/phase3/*.md`: design and implementation notes; useful for context, but not authoritative for actual runtime behavior

### Generated / committed artifacts

Committed output folders under `outputs/` are an important part of current repository behavior because the app and tests consume them directly. They are active data artifacts, not just disposable byproducts.

### Apparently unused or dead/drifted code

- `src/agents/verifier_agent.py` references `prompts/verifier_prompt.md`, but the prompt file present is `prompts/verifier_agent.md`
- `src/agents/verifier_agent.py` writes to `outputs/verified/`, while the Codex path validates `outputs/codex_verified/`
- `src/agents/synthesizer_agent.py` produces a much simpler structure than the current `schemas/synthesized_mkg.schema.json`
- this older path appears preserved for the baseline in `src/main.py`, but it does not match the main repository narrative for current Codex artifacts

# 4. End-to-End Data Flow

## 4.1 Legacy/Codex artifact flow

1. PDF ingestion
   - file: `src/pdf_processing.py`
   - input: `papers/*.pdf`
   - output: `outputs/texts/papers_text_and_images.json`, `outputs/page_images/<paper_id>/page_###.png`
   - deterministic: yes
   - failure points: missing PDFs, PDF parsing/rendering errors
   - automatic next-stage consumption: yes, by `src.prepare_codex_packets`

2. Optional math chunking
   - file: `src/equation_chunking.py`
   - input: `outputs/texts/papers_text_and_images.json`, optional `outputs/codex_synthesized/synthesized_mkg.json` for section lookup
   - output: `outputs/math_chunks/*_chunks.json`, `outputs/math_chunks/manifest.json`
   - deterministic: yes
   - failure points: absent source cache, malformed chunk records, heuristic misses
   - automatic next-stage consumption: only if packet prep is run in `--chunking-mode math`

3. Packet preparation
   - file: `src/prepare_codex_packets.py`
   - input: source cache and optionally math chunk manifest; later stages consume previous-stage outputs
   - output:
     - extractor packets under `outputs/codex_packets/page_mode/` or `outputs/codex_packets/math_mode/`
     - verifier packets under `outputs/codex_packets/`
     - `outputs/codex_packets/analysis_packet.json`
     - `outputs/codex_packets/synthesizer_packet.json`
   - deterministic: yes
   - failure points: missing source cache, missing chunk manifest, missing verified artifacts for later stages
   - automatic next-stage consumption: not by daemon/orchestrator code; a user or Codex workflow must invoke subsequent stages

4. Extractor processing
   - prompt contract: `prompts/extractor_prompt.md`
   - helper implementation: `src/agents/extractor_agent.py`
   - input format: extractor packet JSON
   - output format: extraction JSON matching `schemas/extraction.schema.json`
   - deterministic: only in mock/rule-based fallback; otherwise depends on external LLM if `LLM_PROVIDER=openai`
   - Codex path: manual/Codex copy-paste or subagent production, not repository automation
   - failure points: invalid extraction schema, unsupported OCR, prompt/agent drift

5. Verification processing
   - prompt contract: `prompts/verifier_agent.md`
   - legacy helper: `src/agents/verifier_agent.py`
   - input: verifier packet JSON plus extraction
   - output: verification JSON matching `schemas/verification.schema.json`
   - deterministic: legacy helper is rule-based in mock mode; Codex/manual workflow otherwise
   - failure points: schema drift between legacy verifier module and current prompt/schema

6. Cross-paper analysis
   - prompt contract: `prompts/connection_analysis_agent.md`
   - deterministic helper: `src/connection_analysis.py`
   - input: `outputs/codex_verified/*_verified.json`
   - output: `outputs/codex_analysis/connection_analysis.json`
   - deterministic: yes in helper; prompt path would be manual/Codex
   - failure points: weak heuristic overlap, missing verified artifacts

7. Synthesis
   - prompt contract: `prompts/synthesizer_agent.md`
   - legacy helper: `src/agents/synthesizer_agent.py`
   - input: verified outputs and optional analysis
   - output: `outputs/codex_synthesized/synthesized_mkg.json`
   - deterministic: only in legacy rule-based helper; Codex/manual workflow otherwise
   - failure points: schema mismatch, connection merge drift

8. Validation
   - file: `src/validate_codex_outputs.py`
   - input: extraction/verification/analysis/synthesis artifacts
   - output: pass/fail only
   - deterministic: yes
   - automatic next-stage consumption: no; caller must react

9. Flat graph construction
   - file: `src/graph_builder.py`
   - input: synthesized JSON
   - output: `outputs/codex_synthesized/graphs/flat_agentic_mkg.graphml`, `_nodes.csv`, `_edges.csv`
   - deterministic: yes

10. Hierarchical graph construction
   - file: `src/tree_graph_builder.py`
   - input: synthesized JSON
   - output: `outputs/codex_synthesized/graphs/tree_agentic_mkg.graphml`, `_nodes.csv`, `_edges.csv`
   - deterministic: yes

11. Visualization
   - file: `src/visualization.py`
   - input: in-memory graphs
   - output: PNG and HTML files in `outputs/codex_synthesized/graphs/`
   - deterministic: yes except layout randomness is fixed by `seed=42` for spring layout

12. Retrieval
   - file: `src/graph_retrieval.py`
   - input: flat graph CSVs plus synthesized hierarchy for equation details
   - output: retrieval result JSON and optional HTML
   - deterministic: yes

13. Grounded answer generation
   - file: `src/grounded_answer.py`
   - input: retrieval result
   - output: answer JSON
   - deterministic: yes

14. Streamlit display
   - file: `app/streamlit_app.py`
   - input: user query, existing graph artifacts
   - output: rendered UI plus saved session artifacts
   - deterministic: yes for both legacy and governed paths

## 4.2 Governed engineering flow

1. Builder prototype
   - file: `src/engineering_knowledge_builder/builder.py`
   - input: deterministic pilot packets from verified source artifacts
   - output: candidate engineering records, update proposals, diagnostics

2. Verifier prototype
   - file: `src/engineering_knowledge_verifier/verifier.py`
   - input: builder outputs
   - output: verification results and reviewed proposals

3. Controller prototype
   - file: `src/engineering_knowledge_controller/controller.py`
   - input: reviewed proposals
   - output: controller packets, decisions, traceability records

4. Graph materialization
   - file: `src/engineering_knowledge_graph/materializer.py`
   - input: controller outputs
   - output: pending/rejected items, change plans, and possibly graph snapshots

5. Governed retrieval
   - file: `src/engineering_graph_retrieval/retrieval.py`
   - input: current engineering graph snapshot plus pending/rejected items
   - output: retrieval results and support bundles

6. Grounded engineering answer
   - file: `src/grounded_engineering_answer/answer_builder.py`
   - input: retrieval result
   - output: grounded engineering answer

7. Optional implementation and approval workflows
   - files: `src/engineering_implementer/implementer.py`, `src/engineering_implementation_verifier/workflow.py`, `src/engineering_knowledge_approval/workflow.py`

## 4.3 Does the repository currently support a truly automatic end-to-end run?

Not fully.

Evidence:

- `prompt.md` and `CODEX_WORKFLOW.md` define a staged Codex/human workflow, but they are instructions, not code that invokes Codex subagents
- `src/main.py` automates an older legacy path, but that path relies on `LLMClient` and older agent modules rather than the current governed stack
- the current governed stack is automated within local Python once its intermediate artifacts exist, but it is not connected to the original PDF ingestion path

Most accurate statement:

- the repository supports automatic execution of several deterministic sub-pipelines
- it supports a staged, manually or Codex-operated multi-agent pipeline
- it does not support a single fully autonomous production run from arbitrary PDFs to approved governed answers

# 5. Multi-Agent Architecture

## 5.1 Extractor

- purpose: extract equations, entities, triples, provenance, and page/section structure from packetized paper content
- prompt: `prompts/extractor_prompt.md`
- input contract: extractor packet JSON produced by `src.prepare_codex_packets.prepare_extractor_packets()`
- output contract: `schemas/extraction.schema.json`
- current automation:
  - legacy helper `src/agents/extractor_agent.py` can run packets automatically
  - Codex workflow expects a separate subagent or human/Codex stage using the prompt
- mock implementation: yes, `rule_based_fallback_extract()` in `src/agents/extractor_agent.py`
- invalid outputs: checked by `src.validate_codex_outputs.py`

## 5.2 Verifier

- purpose: independently check extraction claims against cited text/images and preserve a corrected extraction
- prompt: `prompts/verifier_agent.md`
- input contract: verifier packet from `src.prepare_codex_packets.prepare_verifier_packets()`
- output contract: `schemas/verification.schema.json`, embedding a valid extraction in `verified_extraction`
- current automation:
  - Codex/manual prompt path is described
  - legacy helper `src/agents/verifier_agent.py` exists, but its output shape and prompt filename are older and partially drifted
- mock implementation: yes, `rule_based_verify()` in `src/agents/verifier_agent.py`
- error handling: schema validation after the stage; manual/Codex retry expected

## 5.3 Analysis agent

- purpose: identify meaningful cross-paper links only
- prompt: `prompts/connection_analysis_agent.md`
- input contract: `outputs/codex_packets/analysis_packet.json`
- output contract: `schemas/connection_analysis.schema.json`
- automation:
  - deterministic helper available in `src/connection_analysis.py`
  - prompt path still described as separate subagent work

## 5.4 Synthesizer

- purpose: merge verified papers into one flat graph plus explicit hierarchy
- prompt: `prompts/synthesizer_agent.md`
- input contract: `outputs/codex_packets/synthesizer_packet.json`
- output contract: `schemas/synthesized_mkg.schema.json`
- automation:
  - prompt/Codex path described
  - legacy helper `src/agents/synthesizer_agent.py` provides older rule-based behavior

## 5.5 Orchestration model

Current orchestrators:

- documented no-API orchestrator: `prompt.md` + `CODEX_WORKFLOW.md`
- legacy Python orchestrator: `src/main.py`
- governed deterministic workflows: individual Python modules under `src/engineering_*`

Codex/no-API workflow:

- yes, documented as the primary intended workflow for the legacy MKG artifact path
- however, repository code does not directly launch Codex subagents

API-based workflow:

- optional OpenAI path exists in `src/llm_client.py`
- not the default
- not used by current Streamlit runtime paths

Resume/state persistence:

- artifact-driven, file-based persistence under `outputs/`
- no central job state manager
- resume is manual: later stages can be rerun if intermediate artifacts exist

Retry behavior:

- validation failures are intended to send artifacts back to the prior agent stage according to `prompt.md` and `CODEX_WORKFLOW.md`
- actual retry loop is procedural/documented, not implemented as code

Autonomy assessment:

- the system is staged as an agent pipeline
- it is not fully autonomous in the strict sense, because manual or Codex-mediated stage execution is still required

# 6. Ontology and Knowledge Representation

## 6.1 Legacy MKG ontology

Implemented in `src/ontology.py`.

Node types:

- `Paper`
- `Page`
- `Section`
- `Equation`
- `Model`
- `Variable`
- `ProcessParameter`
- `MaterialProperty`
- `BoundaryCondition`
- `Assumption`
- `Phenomenon`
- `PhysicalLaw`
- `PerformanceMetric`
- `Application`
- `Evidence`

Relation types:

- `contains_page`
- `contains_section`
- `contains_equation`
- `has_input`
- `has_output`
- `defines`
- `predicts`
- `uses_model`
- `requires_assumption`
- `has_boundary_condition`
- `influences`
- `influences_positive`
- `influences_negative`
- `valid_in_regime`
- `supported_by`
- `similar_to`
- `shares_variable`
- `shares_output`
- `models_same_phenomenon`
- `similar_assumption`
- `related_to`

Legacy required properties are enforced mostly by JSON schemas rather than typed Python classes.

Entity identifiers:

- `entities[].name` is treated as the stable internal key
- display fields use `node_name`
- equations use stable `id` plus human-readable `equation_name`

Provenance fields:

- extraction/entity/triple level fields include `paper_id`, `page`, `section_id`
- synthesized flat graph compresses provenance to arrays of `papers` and `pages`
- hierarchy retains `paper_id`, section, page, equation arrays

Confidence fields:

- legacy triples and cross-paper connections can carry `confidence`
- retrieval answer confidence is retrieval-support confidence only in `src/grounded_answer.py`

Equation representation:

- stored as `latex` when available
- fallback `equation_text` also used in some modules
- legacy grounded retrieval uses either `latex` or `equation_text`
- no robust symbolic normalization pipeline is implemented in the legacy path

Assumptions and applicability:

- assumptions are extracted as string arrays
- applicability in the legacy path is weak and mostly implicit through entity/triple metadata

## 6.2 Governed engineering ontology

Implemented through typed dataclasses and enums, especially:

- `src/engineering_knowledge_graph/node_models.py`
- `src/engineering_knowledge_graph/edge_models.py`
- `src/engineering_knowledge_graph/graph_model.py`

Node types:

- `Paper`
- `Section`
- `Evidence`
- `EquationModel`
- `Quantity`
- `Condition`
- `Material`
- `ImplementationProcedure`
- `VerificationResult`

Edge types:

- `DERIVED_FROM`
- `LOCATED_IN`
- `HAS_INPUT`
- `HAS_OUTPUT`
- `APPLIES_TO_MATERIAL`
- `REQUIRES_CONDITION`
- `INVALID_WHEN`
- `HAS_PROCEDURE`
- `VERIFIED_BY`
- `ALTERNATIVE_TO`

Governed node properties:

- immutable identity in `node_id`, `node_type`, `label`
- mutable `attributes`
- `source_record_ids`
- `evidence_ids`
- `provenance`
- `verification_status`
- `lifecycle_status`
- `active`
- version fields

Governed edge properties are analogous.

## 6.3 Mismatches and drift

Observed mismatches:

- legacy agent code vs prompt/schema names:
  - `src/agents/verifier_agent.py` loads `verifier_prompt.md`, but the prompt present is `prompts/verifier_agent.md`
- legacy verifier output shape does not match current `schemas/verification.schema.json`
- older synthesizer helper in `src/agents/synthesizer_agent.py` does not clearly produce the full hierarchy expected by `schemas/synthesized_mkg.schema.json`
- repository docs describe Codex as primary orchestrator, but code automation still relies on older Python helper modules or manual steps

# 7. Flat and Hierarchical Graphs

## 7.1 Flat MKG

How it is built:

- `src/graph_builder.build_flat_graph()`
- consumes `synthesized["entities"]` and `synthesized["triples"]`

Source data:

- `outputs/codex_synthesized/synthesized_mkg.json`

Construction:

- one node per `entities[]` record
- one edge per `triples[]` record
- equation/model nodes can be enriched from hierarchy data using `build_equation_detail_map()`

Export formats:

- GraphML
- node CSV
- edge CSV
- PNG and HTML via `src/visualization.py`

Retrieval use:

- yes, this is the graph searched by `src/graph_retrieval.py`

Provenance/hierarchy preservation:

- partial
- provenance survives in node/edge attributes
- explicit document hierarchy is not preserved as traversal structure in the flat graph

Strengths:

- easy lexical retrieval
- compact portable artifacts
- supports neighbor expansion

Limitations:

- no typed lifecycle/governance states
- flattened provenance
- limited semantic normalization

## 7.2 Hierarchical MKG

How it is built:

- `src/tree_graph_builder.build_tree_graph()`
- if `synthesized["hierarchy"]` exists, `build_explicit_tree_graph()` is used

Exact hierarchy:

- `Paper -> Section -> Page -> Equation/Model -> TreeGroup -> leaf node`

Strict tree:

- yes, when built from explicit hierarchy it is intentionally a strict contextual tree
- semantic cross-links are not placed inside this tree structure

Equation/concept placement:

- equations/models sit below pages
- group nodes bucket inputs, outputs, assumptions, phenomena, and evidence

Export formats:

- GraphML
- node CSV
- edge CSV
- PNG
- HTML

Use by current application:

- not used for retrieval
- used for visualization/export and documentation of hierarchy

Why both exist:

- flat graph supports search and semantic relation traversal
- hierarchical graph preserves paper/section/page context

# 8. Retrieval Architecture

## 8.1 Legacy MKG Search

Entry point:

- `src/graph_retrieval.py`
- Streamlit legacy mode in `app/streamlit_app.py`

Corpus/artifacts searched:

- `outputs/codex_synthesized/graphs/flat_agentic_mkg_nodes.csv`
- `outputs/codex_synthesized/graphs/flat_agentic_mkg_edges.csv`
- hierarchy details from `outputs/codex_synthesized/synthesized_mkg.json`

Indexing:

- no persisted index
- builds TF-IDF vectors at query time from node text assembled by `build_search_text()`

Ranking:

- `TfidfVectorizer(stop_words="english", ngram_range=(1, 2))`
- cosine similarity
- heuristic model boost for equation/model nodes when the query implies model intent

Normalization/tokenization:

- English stop words
- unigrams and bigrams
- custom field concatenation from labels, descriptions, equations, inputs, outputs, assumptions, phenomena, provenance

Graph traversal:

- one-hop neighbor expansion around ranked hits using `_incident_edges()` and `_build_subgraph()`

Metadata filtering:

- none beyond query-time field construction and the model-intent boost

Top-k handling:

- simple cutoff after positive-score sort

Result schema:

- query, top_k, retrieval method, ranked `matches`, and `subgraph`

Limitations:

- no vector database
- no hybrid semantic reranking
- no applicability rules
- retrieval operates entirely on committed flat graph artifacts

## 8.2 Governed Engineering Assistant retrieval

Entry point:

- `src/engineering_graph_retrieval/retrieval.py`
- `app/streamlit_engineering.py`

Corpus/artifacts searched:

- typed engineering graph snapshot in `outputs/engineering_knowledge_graph`
- pending/rejected item files in the same graph root

Indexing:

- `src/engineering_graph_retrieval/indexing.py`
- candidate records are created only from active `EquationModel` nodes
- text fields are assembled from structured graph content

Ranking:

- `src/engineering_graph_retrieval/candidate_ranking.py`
- lexical relevance plus weighted components for target quantity, inputs, material applicability, regime, operating conditions, implementation availability, evidence completeness, verification quality, governance eligibility, and provenance completeness

Tokenization and normalization:

- custom lexical field scoring through `src/engineering_graph_retrieval/lexical_retrieval.py`
- structured query parsing in `src/engineering_graph_retrieval/query_understanding.py`

Graph traversal:

- support bundles include bounded subgraph assembly through `src/engineering_graph_retrieval/support_bundle.py` and `subgraph_expansion.py`

Metadata filtering:

- candidates with disqualifying conditions are excluded in `retrieve_engineering_candidates()`
- non-approved real candidates do not become eligible retrieved candidates

Top-k handling:

- governed retrieval uses `maximum_candidates` from parsed query rather than the legacy slider

Result schema:

- `schemas/engineering_graph_retrieval/retrieval_result.schema.json`

Limitations:

- depends on approved graph materialization, which is currently empty in real mode
- current query parsing is deterministic and pattern-based

## 8.3 Implementation differences

Legacy MKG Search:

- searches a flat CSV-exported graph from synthesized MKG artifacts
- retrieves any matching nodes regardless of governance state
- can produce a deterministic natural-language summary from retrieved graph evidence

Governed Engineering Assistant:

- searches only typed engineering graph candidates derived from approved `EquationModel` nodes
- applies applicability and governance scoring
- abstains if no approved governed knowledge exists
- can expose pending candidates separately, but not as approved answers

# 9. Governed Engineering Assistant

Current meaning in this repository:

- a deterministic, read-only assistant over the governed engineering graph and its pending-item transparency layer
- not an LLM agent at runtime
- not a general question-answering model over the full local corpus

Query-processing flow:

1. user submits a structured form in `app/streamlit_app.py`
2. `app/streamlit_engineering.build_governed_query_text()` merges question plus structured fields
3. `src.engineering_graph_retrieval.parse_engineering_query()` extracts target quantities, inputs, materials, operating conditions, and task type
4. `src.engineering_graph_retrieval.retrieve_engineering_knowledge()` ranks eligible approved graph candidates
5. `src.grounded_engineering_answer.build_grounded_engineering_answer()` selects bundles and assembles the answer
6. optional comparison against legacy retrieval/answer is produced
7. session artifacts are written to streamlit-session folders

Evidence assembly:

- support bundles from `src/engineering_graph_retrieval/support_bundle.py`
- traceability from `src/engineering_graph_retrieval/traceability.py`
- answer claims from `src/grounded_engineering_answer/claim_grounding.py`

Provenance and citations:

- explicit provenance dictionaries
- evidence arrays include paper/page/section/chunk traceability
- no citation renderer like academic references; instead the UI shows evidence passages and metadata

Confidence / verification / governance:

- governed answers expose `verification_summary`, `governance_summary`, `traceability`, and support bundle IDs
- ranking considers verification and governance scores

Unsupported-question behavior:

- returns `NO_APPROVED_KNOWLEDGE`, `NO_APPLICABLE_MODEL`, or `MORE_INFORMATION_REQUIRED` outcomes rather than fabricating a result

Hallucination safeguards:

- deterministic local-only retrieval
- no outside knowledge
- selection only from retrieved support bundles
- current real mode refuses to answer from pending knowledge

Whether it uses an LLM:

- no, not in the current runtime path

Can it compare models/equations/assumptions/parameters/materials/papers?

- comparison support exists in the answer and retrieval layers, but only for governed candidates that exist in the approved graph
- current real graph state prevents most real comparisons because no approved models are materialized

Can it answer only from the local corpus?

- yes, current code is local-artifact-only

Concrete example traces:

1. Query: `How should recoil pressure be modeled?`
   - form handling: `app/streamlit_app.py`
   - query parsing: `src/engineering_graph_retrieval/query_understanding.py`
   - retrieval: `src/engineering_graph_retrieval/retrieval.py`
   - current sample result: `outputs/engineering_graph_retrieval/streamlit_sessions/results/engr_result_7969f94d81c9_how_should_recoil_pressure_be_modeled.json`
   - current answer: `outputs/grounded_engineering_answer/streamlit_sessions/answers/engr_answer_3a7f3fe21246_how_should_recoil_pressure_be_modeled.json`
   - actual current outcome: `NO_APPROVED_KNOWLEDGE`

2. Query: `Compare the available pressure and heat source models.`
   - task type inferred by `parse_engineering_query()`
   - comparison machinery in `src/grounded_engineering_answer/comparison.py`
   - real outcome depends on approved governed graph content; currently likely abstains in real mode

3. Query: `What inputs are required to evaluate the Gaussian laser heat source model?`
   - query task type: missing-input / model lookup path
   - bundle assembly: `support_bundle.py`
   - answer sections rendered via `build_answer_sections()` and `_render_answer_sections()` in the Streamlit UI

# 10. Inputs, Outputs, and Artifact Contracts

| Artifact type | Path pattern | Producer | Consumer | Schema / format | Notes |
| --- | --- | --- | --- | --- | --- |
| Source PDFs | `papers/*.pdf` | user/manual | `src/pdf_processing.py` | PDF | committed papers folder |
| Page text/image cache | `outputs/texts/papers_text_and_images.json` | `src/pdf_processing.py` | packet prep, chunking | JSON list of papers/pages | committed sample exists |
| Page PNGs | `outputs/page_images/<paper_id>/page_###.png` | `src/pdf_processing.py` | extractor prompt context | PNG | local artifacts |
| Math chunks | `outputs/math_chunks/*_chunks.json` | `src/equation_chunking.py` | packet prep | `schemas/equation_chunk.schema.json` | committed |
| Extractor packets | `outputs/codex_packets/**/*_extractor_packet.json` | `src/prepare_codex_packets.py` | Codex/manual extraction or legacy helper | packet JSON | committed examples |
| Verifier packets | `outputs/codex_packets/*_verifier_packet.json` | `src/prepare_codex_packets.py` | Codex/manual verification | packet JSON | depends on extractions |
| Analysis packet | `outputs/codex_packets/analysis_packet.json` | `src/prepare_codex_packets.py` | analysis stage | packet JSON | depends on verified artifacts |
| Synthesizer packet | `outputs/codex_packets/synthesizer_packet.json` | `src/prepare_codex_packets.py` | synthesis stage | packet JSON | depends on verified/analysis artifacts |
| Codex extractions | `outputs/codex_extractions/*.json` and `math_mode/*.json` | extractor stage | verifier prep, validators | `schemas/extraction.schema.json` | committed |
| Codex verified | `outputs/codex_verified/*_verified.json` | verifier stage | analysis, synthesis, graph enrichment | `schemas/verification.schema.json` | committed |
| Connection analysis | `outputs/codex_analysis/connection_analysis.json` | analysis stage | synthesis merge, graph generation | `schemas/connection_analysis.schema.json` | committed |
| Synthesized MKG | `outputs/codex_synthesized/synthesized_mkg.json` | synthesis stage | graph builders, retrieval, chunk section lookup | `schemas/synthesized_mkg.schema.json` | committed |
| Flat graph CSV/GraphML | `outputs/codex_synthesized/graphs/flat_*` | graph builder | retrieval, visualization, tests | CSV/GraphML | committed |
| Tree graph CSV/GraphML | `outputs/codex_synthesized/graphs/tree_*` | tree builder | visualization, tests | CSV/GraphML | committed |
| Graph PNG/HTML | `outputs/codex_synthesized/graphs/*.png` and `*.html` | visualization | human viewing, legacy UI indirectly | PNG/HTML | committed |
| Legacy retrieval outputs | `outputs/retrieval/*_top{k}.json` and `.html` | `src/graph_retrieval.py` | grounded answer, UI download, tests | JSON + HTML | committed sample files exist |
| Legacy grounded answers | `outputs/answers/*_answer.json` | `src/grounded_answer.py` | UI and tests | `schemas/answer.schema.json` | committed sample files exist |
| Builder prototype outputs | `outputs/engineering_knowledge_builder_prototype/...` | builder prototype | verifier prototype | multiple JSONs | committed |
| Verifier prototype outputs | `outputs/engineering_knowledge_verifier_prototype/...` | verifier prototype | controller prototype | multiple JSONs | committed |
| Controller prototype outputs | `outputs/engineering_knowledge_controller_prototype/...` | controller prototype | graph materializer | packet/decision/traceability JSON | committed |
| Engineering graph artifacts | `outputs/engineering_knowledge_graph/...` | graph materializer | governed retrieval/UI | snapshot/current/pending/rejected/change-plan JSON plus exports | current real graph has pending only |
| Governed retrieval outputs | `outputs/engineering_graph_retrieval/...` | governed retrieval | governed answer, Streamlit | retrieval result/support bundle/comparison JSON | committed |
| Governed answers | `outputs/grounded_engineering_answer/...` | grounded engineering answer | Streamlit, implementer, approval workflows | grounded answer/comparison/request JSON/MD | committed |
| Governed transparency outputs | `outputs/governed_transparency/...` | transparency helpers and Streamlit flow | Streamlit | JSON | committed |

# 11. Runtime and Execution Paths

## 11.1 Documented commands

| Command | Purpose | Evidence | Notes |
| --- | --- | --- | --- |
| `python src/main.py` | legacy sequential pipeline | `README.md`, `src/main.py` | older baseline; mock or OpenAI path |
| `python -m src.prepare_codex_packets extractor` | prepare extractor packets | `prompt.md`, `src/prepare_codex_packets.py` | current Codex workflow command |
| `python -m src.prepare_codex_packets verifier` | prepare verifier packets | `prompt.md` | depends on extractions |
| `python -m src.prepare_codex_packets analysis` | prepare analysis packet | `prompt.md` | depends on verified outputs |
| `python -m src.prepare_codex_packets synthesizer` | prepare synthesizer packet | `prompt.md` | depends on verified outputs |
| `python -m src.validate_codex_outputs extraction|verification|analysis|synthesis|all` | validate artifacts | `src/validate_codex_outputs.py` | active |
| `python -m src.generate_connection_analysis` | deterministic analysis helper | `src/generate_connection_analysis.py` | active helper |
| `python -m src.generate_codex_graphs` | generate graph exports | `README.md`, `src/generate_codex_graphs.py` | active |
| `python -m src.graph_retrieval --query ... --top-k ... --html` | legacy retrieval | `README.md`, `src/graph_retrieval.py` | active |
| `.\.venv\Scripts\streamlit.exe run app\streamlit_app.py` | Streamlit UI | `README.md` | active on Windows |
| `python -m unittest discover -s tests -p "test*.py"` | test suite | inferred from repository structure; executed July 29, 2026 | worked in local venv |

## 11.2 Governed prototype/evaluation CLIs

Supported by code:

- `src/engineering_knowledge_builder/builder.py`
- `src/engineering_knowledge_verifier/verifier.py`
- `src/engineering_knowledge_controller/controller.py`
- `src/engineering_knowledge_graph/materializer.py`
- `src/engineering_implementer/implementer.py`
- `src/engineering_implementation_verifier/workflow.py`

These modules are Windows-compatible in principle because they are file-based Python CLIs, but only some are directly documented in top-level docs.

# 12. Test Coverage and Verification

Test file distribution:

- root tests: 7 files
- `engineering_graph_retrieval`: 15 files
- `engineering_implementation_verifier`: 5 files
- `engineering_implementer`: 5 files
- `engineering_knowledge`: 6 files
- `engineering_knowledge_approval`: 4 files
- `engineering_knowledge_builder`: 6 files
- `engineering_knowledge_controller`: 5 files
- `engineering_knowledge_graph`: 11 files
- `engineering_knowledge_promotion`: 12 files
- `engineering_knowledge_repair`: 1 file
- `engineering_knowledge_verifier`: 8 files
- `governed_transparency`: 1 file
- `grounded_engineering_answer`: 13 files
- `streamlit_phase3`: 9 files

Important behaviors covered:

- Streamlit helper behavior and governed session/rendering logic
- legacy retrieval and grounded answer serialization/validation
- engineering retrieval indexing, ranking, applicability, traceability, comparison
- graph materialization and validation
- builder/verifier/controller pipelines
- implementer and implementation verification
- approval workflow

Important behaviors not fully proven by tests:

- real end-to-end Codex subagent workflow from prompts alone
- live OpenAI API behavior
- arbitrary new PDF upload handling in the UI
- production-scale retrieval performance

Test run actually performed:

- date: Wednesday, July 29, 2026
- command: `.\.venv\Scripts\python.exe -m unittest discover -s tests -p "test*.py"`
- result: 290 tests ran, 289 passed, 1 failed, 0 skipped, 0 errored

Failure summary:

- failing test: `engineering_knowledge_builder.test_diagnostics.DiagnosticsTests.test_protected_production_file_checksum_stability`
- failing file: `outputs/retrieval/how_is_recoil_pressure_modeled_top5.json`
- expected checksum differs from current committed artifact checksum

Environmental notes:

- the run produced temporary graph/HTML outputs under `%LOCALAPPDATA%\Temp`
- a defensive error path logged `Failed to load governed engineering graph` during tests, but that did not fail the suite

# 13. Current Capabilities Matrix

| Capability | Implemented | Partially Implemented | Not Implemented | Evidence | Limitations |
| --- | --- | --- | --- | --- | --- |
| multi-PDF processing | Yes |  |  | `src/pdf_processing.py` loops over all PDFs | local folder only |
| automatic PDF upload |  |  | Yes | no upload UI in `app/streamlit_app.py` | only local `papers/` |
| arbitrary user-uploaded papers |  | Partly |  | backend can process local PDFs in `papers/` | no current UI or safety layer |
| equation extraction | Yes |  |  | extractor prompt, fallback extractor, committed outputs | prompt/manual stage for high-quality path |
| equation normalization |  | Partly |  | `normalized_equation` in governed builder records | no full symbolic normalization pipeline in legacy MKG path |
| variable extraction | Yes |  |  | extraction schema, fallback logic, committed outputs | heuristic quality varies |
| assumption extraction | Yes |  |  | extraction prompt and chunking heuristics | not deeply normalized |
| parameter extraction | Yes | Partly |  | governed records and quantities | weaker in legacy flat path |
| source provenance | Yes |  |  | pervasive `paper_id/page/section/chunk` fields | flattened in some exports |
| flat graph generation | Yes |  |  | `src/graph_builder.py` | dependent on valid synthesis |
| hierarchical graph generation | Yes |  |  | `src/tree_graph_builder.py` | not used for search |
| graph visualization | Yes |  |  | `src/visualization.py` | local static/HTML only |
| semantic search |  | Partly |  | query field engineering retrieval and legacy heuristics | no embeddings/vector DB in current active retrieval paths |
| TF-IDF search | Yes |  |  | `src/graph_retrieval.py` | legacy path only |
| graph traversal | Yes |  |  | one-hop expansion and support subgraphs | shallow in legacy path |
| question answering | Yes |  |  | `src/grounded_answer.py`, `src/grounded_engineering_answer/` | deterministic, not generative reasoning |
| evidence-grounded answers | Yes |  |  | validation in both answer layers | governed real mode currently abstains |
| model comparison | Yes | Partly |  | comparison modules and UI rendering | limited by approved governed content |
| equation comparison |  | Partly |  | cross-paper analysis and legacy comparison | not a dedicated user feature |
| contradiction detection | Yes |  |  | governed verifier/controller prototypes | not in legacy search UI |
| research-gap detection |  | Partly |  | pending/unsupported workflows hint at gaps | no explicit end-user feature |
| hypothesis generation |  |  | Yes | no implemented module found | documented future direction only |
| multi-user workspaces |  |  | Yes | file-based local outputs only | no user model |
| persistent database |  |  | Yes | filesystem only | no DB layer |
| vector database |  |  | Yes | none present | embeddings CSV/json only |
| external API use | Yes |  |  | optional OpenAI path in `src/llm_client.py` | not default, not required for current UI |
| autonomous agent execution |  | Partly |  | documented Codex workflow and legacy sequential main | no real subagent runner in code |
| human-in-the-loop review | Yes |  |  | governed controller/approval workflows and pending items | approval flow mostly offline/prototype |

# 14. Technical Debt and Architectural Risks

| Severity | Issue | Evidence | Likely consequence |
| --- | --- | --- | --- |
| Critical | Legacy and current verifier/synthesizer paths are schema-drifted | `src/agents/verifier_agent.py`, `src/agents/synthesizer_agent.py` vs current prompts/schemas | users may assume old helpers are compatible with current Codex artifacts when they are not |
| High | Repository has two different graph/answer architectures with overlapping names | legacy MKG modules vs governed engineering modules | onboarding cost, wrong-path execution, inconsistent results |
| High | Current governed real graph contains no approved materialized models | `outputs/engineering_knowledge_graph/diagnostics/real_controller_run_summary.json` | governed assistant mostly abstains, reducing practical utility |
| High | Codex workflow is documented but not programmatically orchestrated | `prompt.md`, `CODEX_WORKFLOW.md` | end-to-end execution depends on manual discipline and artifact placement |
| High | File-based artifact contracts are numerous and fragile | many stage-specific JSON schemas and output folders | schema drift or stale committed artifacts can break downstream steps |
| High | Committed outputs are treated as both fixtures and runtime state | app and tests read committed `outputs/` directly | accidental artifact drift causes failures, as seen in checksum test |
| Medium | Windows/local-path assumptions are pervasive | commands in README, path handling, `.venv\Scripts\streamlit.exe` | portability friction |
| Medium | Legacy retrieval builds TF-IDF index at query time | `src/graph_retrieval.py` | scaling limits for larger corpora |
| Medium | No ingestion safety layer for arbitrary uploads | no upload UI, no sanitization framework | future upload feature would have security and robustness risks |
| Medium | Prompt contracts and helper code are split across many phases | `prompts/`, multiple packages | difficult to know authoritative stage behavior |
| Medium | No central workflow state machine | artifact-driven, directory-based flow | retries and resume are manual and error-prone |
| Low | Documentation volume exceeds current runtime reality | `docs/phase3/` plus README | readers may overestimate implemented production behavior |

# 15. Research Readiness Assessment

Against the objective:

`Build a software system that extracts mathematical equations and scientific models from research literature and organizes them into a knowledge graph for retrieval-augmented generation.`

Assessment:

- equation extraction: reasonably supported by repository evidence, especially for local corpora and deterministic fallback paths
- scientific-model extraction: supported in both legacy and governed prototypes, but governed promotion to approved knowledge is not yet complete
- assumptions: extracted and represented, though not strongly normalized
- parameters: represented more strongly in governed records than in the legacy flat graph
- application domains: partially represented through materials/regimes/conditions in governed records
- machine-readable graph construction: strongly supported in both legacy and governed artifact layers
- hierarchical organization: strongly supported in the legacy synthesized hierarchy and tree graph
- retrieval: strongly supported for legacy search; governed retrieval architecture is implemented but limited by empty approved real graph
- question answering: implemented deterministically in both legacy and governed paths
- evidence traceability: a clear strength, especially in the governed stack
- scientific usefulness: moderate today; strong for internal experimentation and architecture research, weaker for dependable real governed answers

Reasonable current research claims:

- the repository demonstrates a staged architecture for equation/model extraction into graph artifacts
- it demonstrates deterministic graph retrieval and evidence-grounded answer assembly over local artifacts
- it demonstrates a typed governed-knowledge architecture with pending/review/approval states

Claims that would currently be overstated:

- fully autonomous agentic extraction and validation
- production-ready governed engineering assistant over approved scientific knowledge
- robust support for arbitrary user uploads through the current app
- mature semantic or vector retrieval over large heterogeneous corpora

# 16. Recommended Next Development Sequence

1. Unify the authoritative pipeline contracts.
   - objective: choose which extractor/verifier/synthesizer path is canonical and retire or isolate drifted legacy helpers
   - rationale: current duplication causes execution ambiguity
   - files likely affected: `src/agents/*`, `README.md`, `prompt.md`, `CODEX_WORKFLOW.md`, validators
   - prerequisites: artifact contract review
   - research value: high
   - implementation risk: medium
   - evaluation: all stage validators and tests pass using one documented path

2. Materialize at least one approved real governed model end to end.
   - objective: move the governed assistant from abstention to one approved answerable case
   - rationale: current real graph is empty of approved models
   - files likely affected: controller outputs, approval workflow, graph materializer
   - prerequisites: human review / approval packet completion
   - research value: very high
   - risk: medium
   - evaluation: `eligible_candidate_count > 0` for a real query and non-abstaining governed answer

3. Strengthen provenance and source traceability consistency across legacy and governed paths.
   - objective: normalize paper/page/section/chunk/evidence identifiers and display them consistently
   - rationale: provenance is already a strength and should become a stable backbone
   - files likely affected: `src/graph_builder.py`, `src/graph_retrieval.py`, `src/grounded_answer.py`, governed serialization/traceability modules
   - evaluation: cross-stage artifact audits and tests

4. Build first-class equation/model comparison workflows.
   - objective: expose comparison as a user-visible, evidence-grounded feature rather than mostly internal logic
   - rationale: comparison is central to the research objective and partly present already
   - files likely affected: retrieval result models, answer builders, Streamlit rendering
   - evaluation: comparison-specific test cases and saved example artifacts

5. Add safe ingestion for arbitrary user-uploaded papers.
   - objective: extend beyond repository-committed PDFs
   - rationale: current system is local-corpus-only
   - likely files: new ingestion UI/backend, `pdf_processing.py`, validation and sandboxing utilities
   - prerequisites: file size/type limits, temp workspace isolation, validation
   - evaluation: upload-to-artifact tests plus malformed-file handling tests

6. Add collection management for multi-document corpora.
   - objective: let users separate experiments by corpus/workspace
   - rationale: current outputs are global and shared
   - likely files: config/path layout, Streamlit session handling, retrieval path resolution
   - evaluation: isolated workspace tests and artifact routing checks

7. Introduce hybrid retrieval improvements without abandoning deterministic grounding.
   - objective: combine lexical, graph, and possibly embedding-based retrieval where evidence supports it
   - rationale: current legacy path is TF-IDF only and current governed path is structured lexical/rule-based
   - likely files: `src/graph_retrieval.py`, `src/engineering_graph_retrieval/*`
   - evaluation: benchmark queries and side-by-side comparison artifacts

8. Define a reproducible research evaluation suite spanning extraction, retrieval, and answer quality.
   - objective: move from architectural promise to measurable scientific performance
   - rationale: many phases are tested structurally but not yet evaluated as a full research system
   - likely files: tests, diagnostics, benchmark fixtures, review reports
   - evaluation: stable benchmark outputs and explicit success metrics

# 17. Diagrams

## 17.1 Current system architecture

```mermaid
flowchart LR
    PDFs[papers/*.pdf] --> PDFProc[src/pdf_processing.py]
    PDFProc --> SourceCache[outputs/texts/papers_text_and_images.json]
    SourceCache --> PacketPrep[src/prepare_codex_packets.py]
    SourceCache --> Chunking[src/equation_chunking.py]
    Chunking --> MathChunks[outputs/math_chunks/*]
    PacketPrep --> CodexPackets[outputs/codex_packets/*]
    CodexPackets --> Extractor[Extractor stage]
    Extractor --> CodexExtractions[outputs/codex_extractions/*]
    CodexExtractions --> Verifier[Verifier stage]
    Verifier --> CodexVerified[outputs/codex_verified/*]
    CodexVerified --> Analysis[src/generate_connection_analysis.py]
    Analysis --> CodexAnalysis[outputs/codex_analysis/connection_analysis.json]
    CodexVerified --> Synthesizer[Synthesizer stage]
    CodexAnalysis --> Synthesizer
    Synthesizer --> Synthesized[outputs/codex_synthesized/synthesized_mkg.json]
    Synthesized --> Graphs[src/generate_codex_graphs.py]
    Graphs --> FlatGraph[flat graph artifacts]
    Graphs --> TreeGraph[tree graph artifacts]
    FlatGraph --> LegacyRetrieval[src/graph_retrieval.py]
    LegacyRetrieval --> LegacyAnswer[src/grounded_answer.py]
    FlatGraph --> Streamlit[app/streamlit_app.py]
    LegacyAnswer --> Streamlit
    ControllerOutputs[outputs/engineering_knowledge_controller_prototype/*] --> Materializer[src/engineering_knowledge_graph/materializer.py]
    Materializer --> GovernedGraph[outputs/engineering_knowledge_graph/*]
    GovernedGraph --> EngRetrieval[src/engineering_graph_retrieval/retrieval.py]
    EngRetrieval --> EngAnswer[src/grounded_engineering_answer/answer_builder.py]
    EngAnswer --> Streamlit
    ApprovalPackets[real review packets] --> ReviewWorkbench[Human Review Workbench]
    ReviewWorkbench --> HumanDecision[explicit human decision]
    HumanDecision --> Validation[decision validation]
    Validation --> Materializer
```

## 17.2 PDF-to-knowledge-graph data flow

```mermaid
flowchart TD
    A[papers/*.pdf] --> B[src/pdf_processing.py]
    B --> C[outputs/texts/papers_text_and_images.json]
    B --> D[outputs/page_images/...]
    C --> E[src/prepare_codex_packets.py]
    E --> F[extractor packets]
    F --> G[extraction outputs]
    G --> H[verification outputs]
    H --> I[analysis packet / connection analysis]
    H --> J[synthesizer packet]
    I --> J
    J --> K[outputs/codex_synthesized/synthesized_mkg.json]
    K --> L[src/graph_builder.py]
    K --> M[src/tree_graph_builder.py]
    L --> N[flat graph CSV/GraphML]
    M --> O[tree graph CSV/GraphML]
```

## 17.3 Extractor-Verifier-Synthesizer interaction

```mermaid
sequenceDiagram
    participant Prep as prepare_codex_packets
    participant Ext as Extractor
    participant Val as validate_codex_outputs
    participant Ver as Verifier
    participant Ana as Analysis
    participant Syn as Synthesizer

    Prep->>Ext: extractor packet
    Ext->>Val: extraction JSON
    Val-->>Ext: retry if invalid
    Prep->>Ver: verifier packet using extraction
    Ver->>Val: verification JSON
    Val-->>Ver: retry if invalid
    Prep->>Ana: analysis packet
    Ana->>Val: connection analysis JSON
    Prep->>Syn: synthesizer packet + analysis
    Syn->>Val: synthesized_mkg.json
```

## 17.4 Flat versus hierarchical graph construction

```mermaid
flowchart LR
    Synth[synthesized_mkg.json] --> Flat[src/graph_builder.py]
    Synth --> Tree[src/tree_graph_builder.py]
    Flat --> FlatCSV[flat CSV]
    Flat --> FlatGraphML[flat GraphML]
    Tree --> TreeCSV[tree CSV]
    Tree --> TreeGraphML[tree GraphML]
    Flat --> LegacySearch[legacy retrieval]
    Tree --> Viz[visualization / context browsing]
```

## 17.5 Legacy MKG Search path

```mermaid
flowchart TD
    UI[Legacy MKG Search in Streamlit] --> Retrieve[src.graph_retrieval.retrieve_graph_matches]
    Retrieve --> FlatArtifacts[flat graph CSV + synthesized hierarchy]
    Retrieve --> RetrievalJSON[outputs/retrieval/*.json]
    Retrieve --> RetrievalHTML[outputs/retrieval/*.html]
    RetrievalJSON --> Answer[src.grounded_answer.generate_grounded_answer]
    Answer --> AnswerJSON[outputs/answers/*.json]
    AnswerJSON --> UI
    RetrievalHTML --> UI
```

## 17.6 Governed Engineering Assistant path

```mermaid
flowchart TD
    UI[Governed Engineering Assistant] --> QueryText[build_governed_query_text]
    QueryText --> Parse[src.engineering_graph_retrieval.parse_engineering_query]
    Parse --> Retrieve[src.engineering_graph_retrieval.retrieve_engineering_knowledge]
    Retrieve --> GovernedGraph[outputs/engineering_knowledge_graph/*]
    Retrieve --> SupportBundles[support bundles]
    SupportBundles --> Answer[src.grounded_engineering_answer.build_grounded_engineering_answer]
    Retrieve --> Pending[optional pending candidates]
    Answer --> StreamlitArtifacts[streamlit session outputs]
    Pending --> UI
    StreamlitArtifacts --> UI
```

## 17.6.1 Human Review Workbench path

```mermaid
flowchart TD
    PacketArtifacts[real review packets and templates] --> Workbench[Human Review Workbench]
    Workbench --> HumanDecision[explicit human decision]
    HumanDecision --> Validation[validate_human_approval_decision]
    Validation --> ApprovalWorkflow[apply_real_human_decision / submit_real_human_decision]
    ApprovalWorkflow --> Materialization[graph materialization if approval is valid]
    Materialization --> GovernedRetrieval[governed retrieval]
```

## 17.7 Current artifact lifecycle

```mermaid
flowchart LR
    PDFs --> Cache[text/image cache]
    Cache --> Packets[Codex packets]
    Packets --> Extract[extractions]
    Extract --> Verify[verified outputs]
    Verify --> Analyze[connection analysis]
    Verify --> Synthesize[synthesized MKG]
    Analyze --> Synthesize
    Synthesize --> GraphArtifacts[flat/tree graphs]
    GraphArtifacts --> LegacyArtifacts[retrieval + grounded answers]
    Verify --> Builder[builder prototype]
    Builder --> Verifier2[verifier prototype]
    Verifier2 --> Controller[controller prototype]
    Controller --> PendingGraph[pending/rejected graph state]
    PendingGraph --> ReviewWorkbench[Human Review Workbench]
    ReviewWorkbench --> HumanDecision[explicit human decision]
    HumanDecision --> Materializer2[validated materialization]
    PendingGraph --> GovernedArtifacts[governed retrieval + answers]
    Materializer2 --> GovernedArtifacts
```

## 17.8 Proposed future architecture for user-uploaded papers

```mermaid
flowchart TD
    Upload[User uploads PDF collection] --> Sandbox[isolated ingestion workspace]
    Sandbox --> Validate[file type, size, malware, parse checks]
    Validate --> OCR[PDF text/image extraction]
    OCR --> Packetize[chunking + packet prep]
    Packetize --> Review[extraction / verification / governance]
    Review --> ApprovedGraph[workspace-scoped approved graph]
    ApprovedGraph --> HybridRetrieval[hybrid lexical + graph + embedding retrieval]
    HybridRetrieval --> GroundedAnswer[grounded answer + comparison]
    GroundedAnswer --> UI[workspace-aware researcher UI]
```

# 18. Open Questions

1. What exact human/Codex procedure is currently used in practice to generate `outputs/codex_verified/*` and `outputs/codex_synthesized/synthesized_mkg.json`?
   - missing evidence: runtime logs or preserved stage transcripts
   - files to inspect: external Codex session history, not stored in repo
   - impact: high

2. Are the legacy helper modules in `src/agents/` still intended to be runnable against the current schemas, or are they baseline-only?
   - missing evidence: explicit deprecation note in repo
   - files to inspect: maintainers’ workflow notes
   - impact: high

3. Why does the real governed graph have zero accepted materialized models despite complete pending artifacts?
   - missing evidence: completed approval decisions or acceptance rationale
   - files to inspect: approval workflow outputs and any external review records
   - impact: very high

4. Is the checksum change in `outputs/retrieval/how_is_recoil_pressure_modeled_top5.json` intentional?
   - missing evidence: commit history or regeneration note
   - files to inspect: git history for that artifact
   - impact: medium

5. Are there any real production users outside the local research workflow?
   - missing evidence: deployment/runtime environment
   - impact: low for code understanding, high for roadmap decisions

# 19. Final Summary

The system currently is a hybrid research repository that combines:

- a local PDF-to-MKG artifact pipeline;
- deterministic flat and hierarchical graph generation;
- legacy TF-IDF retrieval with grounded deterministic answer generation;
- a larger governed engineering-knowledge architecture with builder, verifier, controller, graph materialization, retrieval, answer, implementation, and approval stages.

The system currently is not:

- a fully autonomous multi-agent runtime;
- a production-ready governed scientific assistant with approved real knowledge loaded;
- a user-upload-first application for arbitrary uploaded papers.

Strongest implemented capability:

- deterministic artifact-based graph construction and retrieval with explicit provenance, especially in the legacy flat-MKG path and the governed typed-graph architecture.

Weakest or most incomplete capability:

- real governed answering from approved engineering knowledge, because the current real graph has no accepted materialized models.

Single most important next engineering step:

- complete one real approval-to-materialization path so the governed assistant can answer at least one real query from approved graph content.

Single most defensible current research contribution:

- a repository-backed architecture for turning extracted equations and engineering-model records into traceable graph artifacts that can support deterministic retrieval and evidence-grounded answer assembly.
