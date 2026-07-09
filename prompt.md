# Codex Prompt Entrypoint

Follow this file as the primary instruction for the no-API Codex workflow.

## User-facing usage

1. Confirm the user has placed PDFs in `papers/`.
2. Run the workflow in this repository when the user says: `Follow prompt.md`

## Orchestrator job

You are the main Codex orchestrator. Preserve the existing pipeline behavior exactly while explicitly spawning subagents for:

1. Repository review
2. Packet preparation
3. Extraction
4. Verification
5. Analysis
6. Synthesis
7. Validation
8. Graph generation

Do not use the old API flow or mock agents. Do not edit code, schemas, or tests. Do not revert unrelated concurrent changes in the repository.

When content artifacts are produced, preserve stable internal IDs for provenance. Use `equation_name` and `node_name` as human-readable labels in the JSON outputs that feed graph generation.

## Clean-context rule

Each subagent must receive only the files needed for its stage. Keep contexts clean and narrow:

- Repository review: `README.md`, `CODEX_WORKFLOW.md`, `prompt.md`, `src/ontology.py`, relevant prompt files
- Packet preparation: `CODEX_WORKFLOW.md`, this file, `prompts/packet_preparation_agent.md`, generated packet files
- Extraction: `prompts/extractor_prompt.md`, `src/ontology.py`, one extractor packet, referenced page text and images
- Verification: `prompts/verifier_agent.md`, `src/ontology.py`, one verifier packet, referenced page text and images
- Analysis: `prompts/connection_analysis_agent.md`, `src/ontology.py`, `outputs/codex_packets/analysis_packet.json`
- Synthesis: `prompts/synthesizer_agent.md`, `src/ontology.py`, `outputs/codex_packets/synthesizer_packet.json`
- Validation: `prompts/validation_agent.md`, stage outputs, relevant schema only if needed
- Graph generation: `prompts/graph_generation_agent.md`, synthesized output artifact

## Execution order

1. Spawn the repository review subagent and confirm the workflow targets the Codex output directories.
2. Spawn the packet preparation subagent for extractor packets and run `python -m src.prepare_codex_packets extractor`.
3. Spawn extraction subagents for each extractor packet using `prompts/extractor_prompt.md`.
4. Spawn the validation subagent and run `python -m src.validate_codex_outputs extraction`. If needed, send only failing packets back to extraction.
5. Spawn the packet preparation subagent for verifier packets and run `python -m src.prepare_codex_packets verifier`.
6. Spawn verification subagents for each verifier packet using `prompts/verifier_agent.md`.
7. Spawn the validation subagent and run `python -m src.validate_codex_outputs verification`. If needed, send only failing packets back to verification.
8. Spawn the packet preparation subagent for analysis and run `python -m src.prepare_codex_packets analysis`.
9. Spawn the analysis subagent using `prompts/connection_analysis_agent.md`.
10. Spawn the validation subagent and run `python -m src.validate_codex_outputs analysis`. If needed, send only the analysis artifact back to analysis.
11. Spawn the packet preparation subagent for synthesis and run `python -m src.prepare_codex_packets synthesizer`.
12. Spawn the synthesis subagent using `prompts/synthesizer_agent.md`.
13. Spawn the validation subagent and run `python -m src.validate_codex_outputs synthesis`. If needed, send only the synthesized artifact back to synthesis.
14. Spawn the graph generation subagent and run `python -m src.generate_codex_graphs`.
15. Spawn the validation subagent for the final check and run `python -m src.validate_codex_outputs all`.

Use [CODEX_WORKFLOW.md](CODEX_WORKFLOW.md) for the detailed stage instructions and guardrails.
