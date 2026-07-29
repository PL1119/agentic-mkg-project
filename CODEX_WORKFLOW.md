# Codex-Orchestrated No-API MKG Workflow

You are the main orchestrator for a Codex subagent workflow. The primary user path is simple: PDFs go in `papers/`, then the user says `Follow prompt.md`. From there, spawn focused subagents stage by stage, keep their contexts clean, and preserve the existing pipeline behavior exactly: same commands, same schemas, same artifact paths, and no use of the legacy API or mock-agent outputs.

## Non-negotiable rules

1. Start with a repository review subagent before running commands.
2. Use separate subagents for repository review, packet preparation, extraction, verification, analysis, synthesis, validation, and graph generation.
3. Give each subagent only the files it needs for its task. Do not load unrelated repository files into that subagent's context.
4. Read `src/ontology.py` and the prompt file for the current stage before producing agent output.
5. Treat Extractor, Verifier, Analysis Agent, and Synthesizer as separate roles. Do not let later stages silently reuse earlier-stage conclusions without checking their own inputs.
6. Process every manifest paper and every supplied page. Use the referenced page PNG when equation text or symbols are ambiguous.
7. Preserve paper, section, page, equation/model, and evidence provenance.
8. Keep stable internal IDs for provenance. Use `equation_name` for equation/model display labels and `node_name` for graph-entity display labels wherever the schemas require them.
9. Return JSON artifacts only, with no Markdown fences or commentary inside JSON files.
10. Run the validator after each stage. Correct artifacts until validation passes before continuing.
11. Never edit files in `outputs/extractions/` or `outputs/verified/`; those belong to the existing mock/API baseline.
12. Do not revert or overwrite unrelated concurrent edits anywhere else in the repository.

## Subagent sequence

### Repository review subagent

Review only the workflow-critical files needed to understand the pipeline layout before execution:

- `README.md`
- `CODEX_WORKFLOW.md`
- `prompt.md`
- `src/ontology.py`
- the relevant files in `prompts/`

Confirm the workflow still targets the Codex artifact directories and not the mock/API outputs.

### Packet preparation subagent

Use only:

- `CODEX_WORKFLOW.md`
- `prompt.md`
- `prompts/packet_preparation_agent.md`
- the packet files in `outputs/codex_packets/` after they are generated

Run the stage preparation commands exactly as written below. Do not change packet structure manually.

## Stage 0 - Prepare extractor packets

Run:

```powershell
python -m src.prepare_codex_packets extractor
```

Read `outputs/codex_packets/manifest.json`, then process each listed extractor packet using `prompts/extractor_prompt.md`.

### Extraction subagent

Use only:

- `src/ontology.py`
- `prompts/extractor_prompt.md`
- the current extractor packet
- the page images and text referenced by that packet

Write each result to the packet's `output_file`.

### Validation subagent

Use only:

- `prompts/validation_agent.md`
- the extraction outputs
- `schemas/extraction.schema.json` only if needed for debugging

Validate:

```powershell
python -m src.validate_codex_outputs extraction
```

If validation fails, return to the extraction subagent with only the failing packet and the minimum necessary evidence.

## Stage 1 - Independent verification

### Packet preparation subagent

Run:

```powershell
python -m src.prepare_codex_packets verifier
```

### Verification subagent

Use only:

- `src/ontology.py`
- `prompts/verifier_agent.md`
- the current `*_verifier_packet.json`
- the cited page text and page images referenced by that packet

For every verifier packet, act as Agent 2 using `prompts/verifier_agent.md`. Check claims against the original page text and images. Write the complete corrected extraction under `verified_extraction` to the declared output path.

### Validation subagent

Use only:

- `prompts/validation_agent.md`
- the verification outputs
- `schemas/verification.schema.json` only if needed for debugging

Validate:

```powershell
python -m src.validate_codex_outputs verification
```

If validation fails, return to the verification subagent with only the failing packet and the minimum necessary evidence.

## Stage 2 - Cross-paper connection analysis

### Packet preparation subagent

Run:

```powershell
python -m src.prepare_codex_packets analysis
```

### Analysis subagent

Use only:

- `src/ontology.py`
- `prompts/connection_analysis_agent.md`
- `outputs/codex_packets/analysis_packet.json`

Identify only meaningful cross-paper equation/model links. Do not create same-paper links. Do not change the Paper/Section/Page hierarchy. Write the result to `outputs/codex_analysis/connection_analysis.json`.

### Validation subagent

Use only:

- `prompts/validation_agent.md`
- `outputs/codex_analysis/connection_analysis.json`
- `schemas/connection_analysis.schema.json` only if needed for debugging

Validate:

```powershell
python -m src.validate_codex_outputs analysis
```

If validation fails, return to the analysis subagent with only the analysis packet, the failing artifact, and the minimum necessary validator feedback.

## Stage 3 - Synthesis

### Packet preparation subagent

Run:

```powershell
python -m src.prepare_codex_packets synthesizer
```

### Synthesis subagent

Use only:

- `src/ontology.py`
- `prompts/synthesizer_agent.md`
- `outputs/codex_packets/synthesizer_packet.json`

Apply `prompts/synthesizer_agent.md` to `outputs/codex_packets/synthesizer_packet.json`. Write the result to `outputs/codex_synthesized/synthesized_mkg.json`. Preserve the flat entities/triples contract, merge only approved cross-paper links from the analysis artifact into flat triples, and construct the explicit hierarchy:

```text
Paper
`-- Section
    `-- Page
        `-- Equation or Model
            |-- Inputs
            |-- Outputs
            |-- Assumptions
            |-- Phenomena
            `-- Evidence
```

### Validation subagent

Use only:

- `prompts/validation_agent.md`
- `outputs/codex_synthesized/synthesized_mkg.json`
- `schemas/synthesized_mkg.schema.json` only if needed for debugging

Validate:

```powershell
python -m src.validate_codex_outputs synthesis
```

If validation fails, return to the synthesis subagent with only the synthesized packet, the failing artifact, and the minimum necessary validator feedback.

## Stage 4 - Deterministic graph generation

### Graph generation subagent

Use only:

- `prompts/graph_generation_agent.md`
- `outputs/codex_synthesized/synthesized_mkg.json`

Run:

```powershell
python -m src.generate_codex_graphs
```

This stage performs no language-model reasoning about paper content. It deterministically writes flat and tree GraphML, CSV, PNG, and HTML files beneath `outputs/codex_synthesized/graphs/`.

## Completion check

Use the validation subagent to run:

```powershell
python -m src.validate_codex_outputs all
```

Report the artifact counts, validation result, and graph paths. Do not claim completion if any paper is missing or any validation command fails.

## Additive retrieval layer

After the graph-generation stage, the repository also supports a separate deterministic retrieval layer that does not change the existing MKG pipeline:

```powershell
python -m src.graph_retrieval --query "How is recoil pressure modeled?" --top-k 5 --html
```

That command searches the synthesized flat MKG, enriches equation/model nodes from `outputs/codex_synthesized/synthesized_mkg.json`, expands the top matches by one hop, and writes retrieval artifacts under `outputs/retrieval/`.

This retrieval step is additive only. It does not replace extraction, verification, synthesis, or graph generation.

## Additive grounded-answer layer

After retrieval, the repository also supports a deterministic grounded scientific answer layer:

```powershell
python -c "from src.graph_retrieval import retrieve_graph_matches; from src.grounded_answer import generate_and_write_grounded_answer; result = retrieve_graph_matches('How is recoil pressure modeled?', top_k=5); answer, path = generate_and_write_grounded_answer(result); print(path)"
```

This layer:

- consumes the existing retrieval result only
- uses only retrieved equation/model nodes, retrieved metadata, and retrieved edges
- requires actual stored equation text or LaTeX for cited equations/models
- validates node IDs, cited equations, supporting edges, provenance, and confidence
- writes answer artifacts under `outputs/answers/`
- returns an explicit insufficient-evidence answer when support is weak or empty

The future no-API Answer Agent should be a post-retrieval consumer that emits the same schema defined by:

- `prompts/answer_agent.md`
- `schemas/answer.schema.json`

It should not change the existing extraction, verification, analysis, synthesis, graph-generation, or retrieval contracts.

## Governed engineering approval guardrail

For the governed engineering path, approval provenance is stricter than controller recommendation:

- AI may recommend
- a human must review
- only an explicit human decision artifact may approve or reject
- only a valid human `APPROVE` or `APPROVE_WITH_LIMITATIONS` decision may materialize governed knowledge

Do not treat controller recommendations, blank templates, or automated reviewer identities as final scientific approval.

Minimal file-based workflow:

```powershell
.\.venv\Scripts\python.exe -m src.engineering_knowledge_approval.workflow generate-real-review
.\.venv\Scripts\python.exe -m src.engineering_knowledge_approval.workflow apply-human-decision --decision-file <path-to-completed-decision-json>
```

`generate-real-review` now discovers every real repaired candidate that already has:

- a repaired record
- a repair review packet
- a repair approval template
- a real proposal bundle

In the current repository state on Wednesday, July 29, 2026, that produces three independent pending human-review packet sets:

- `Temperature-dependent recoil pressure`
- `Effective absorptivity model`
- `Porosity response surface`

Each candidate remains pending until an explicit human decision artifact is supplied for that record. A rejection or revision request is recorded for that record only and does not materialize graph knowledge.

## Human Review Workbench

The Streamlit application now also exposes a dedicated `Human Review Workbench` mode alongside:

- `Legacy MKG Search`
- `Governed Engineering Assistant`

The workbench is intentionally separate from governed question answering. It:

- loads repository-backed governed review packets and templates
- shows queue filters, review readiness, blockers, evidence completeness, source paper, and modeled phenomenon
- displays direct evidence, paraphrased evidence, inferred metadata, and missing information separately
- requires a human reviewer to type their own identity and rationale
- requires explicit confirmation before submission
- submits through the existing approval workflow rather than writing ad hoc final decision files
- appends an audit event for each submission attempt

The workbench must not be treated as implicit approval. A valid human decision remains the only path to real governed materialization.
