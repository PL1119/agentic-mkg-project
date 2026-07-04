# Codex-Orchestrated No-API MKG Workflow

You are the orchestration layer for a three-agent Mathematical Knowledge Graph pipeline. No OpenAI API call, API key, `src/llm_client.py`, or mock agent output is used in this workflow. Work stage by stage and write only schema-valid JSON artifacts to the paths declared in each packet.

## Non-negotiable rules

1. Read `src/ontology.py` and all three files in `prompts/` before producing agent output.
2. Treat Extractor, Verifier, and Synthesizer as separate roles. Do not let the Verifier silently reuse the Extractor's conclusions.
3. Process every manifest paper and every supplied page. Use the referenced page PNG when equation text or symbols are ambiguous.
4. Preserve paper, section, page, equation/model, and evidence provenance.
5. Return JSON artifacts only—no Markdown fences or commentary inside JSON files.
6. Run the validator after each stage. Correct artifacts until validation passes before continuing.
7. Never edit files in `outputs/extractions/`, `outputs/verified/`, or `outputs/graphs/`; those belong to the existing mock/API baseline.

## Stage 0 — Prepare extractor packets

Run:

```powershell
python -m src.prepare_codex_packets extractor
```

Read `outputs/codex_packets/manifest.json`, then process each listed extractor packet using `prompts/extractor_prompt.md`. Write each result to the packet's `output_file`.

Validate:

```powershell
python -m src.validate_codex_outputs extraction
```

## Stage 1 — Independent verification

Run:

```powershell
python -m src.prepare_codex_packets verifier
```

For every `*_verifier_packet.json`, act as Agent 2 using `prompts/verifier_agent.md`. Check claims against the original page text and images. Write the complete corrected extraction under `verified_extraction` to the declared output path.

Validate:

```powershell
python -m src.validate_codex_outputs verification
```

## Stage 2 — Synthesis

Run:

```powershell
python -m src.prepare_codex_packets synthesizer
```

Apply `prompts/synthesizer_agent.md` to `outputs/codex_packets/synthesizer_packet.json`. Write the result to `outputs/codex_synthesized/synthesized_mkg.json`. Preserve the flat entities/triples contract and construct the explicit hierarchy:

```text
Paper
└── Section
    └── Page
        └── Equation or Model
            ├── Inputs
            ├── Outputs
            ├── Assumptions
            ├── Phenomena
            └── Evidence
```

Validate:

```powershell
python -m src.validate_codex_outputs synthesis
```

## Stage 3 — Deterministic graph generation

Run:

```powershell
python -m src.generate_codex_graphs
```

This stage performs no language-model work. It deterministically writes flat and tree GraphML, CSV, PNG, and HTML files beneath `outputs/codex_synthesized/graphs/`. The tree visualization uses a fixed hierarchical layout with physics disabled.

## Completion check

Run `python -m src.validate_codex_outputs all`. Report the artifact counts, validation result, and graph paths. Do not claim completion if any paper is missing or any validation command fails.
