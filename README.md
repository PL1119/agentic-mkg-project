# Agentic Mathematical Knowledge Graph Pipeline

This project builds flat and hierarchical Mathematical Knowledge Graphs from scientific PDFs. Its primary workflow uses ChatGPT/Codex in VS Code as the three-agent orchestrator and requires no OpenAI API key. The original Python mock/API pipeline remains available unchanged as a baseline.

## Architecture

```text
PDFs → deterministic paper packets
     → Agent 1: Extractor (Codex + extractor_prompt.md)
     → Agent 2: Verifier (Codex + verifier_agent.md)
     → Agent 3: Synthesizer (Codex + synthesizer_agent.md)
     → schema validation
     → deterministic flat and tree graph generation
```

The hierarchical graph is an actual directed tree:

```text
Paper → Section → Page → Equation/Model
                         → Inputs/Outputs/Assumptions/Phenomena/Evidence
```

## Installation

PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

No `.env` file or API key is required for the Codex workflow.

## Run with Codex in VS Code

Open the repository in VS Code and give Codex this instruction:

> Read `CODEX_WORKFLOW.md` and execute the complete no-API MKG workflow. Coordinate the Extractor, Verifier, and Synthesizer roles using their prompt files, validate every JSON stage, and generate both graph forms. Process every paper and do not use the old API or mock agents.

Codex will run the preparation commands, create the agent artifacts, validate them, and build the graphs. Full stage-by-stage commands and safeguards are in [CODEX_WORKFLOW.md](CODEX_WORKFLOW.md).

### Output locations

- `outputs/codex_packets/` — deterministic inputs for all three agents
- `outputs/codex_extractions/` — Agent 1 JSON
- `outputs/codex_verified/` — Agent 2 JSON
- `outputs/codex_synthesized/synthesized_mkg.json` — Agent 3 JSON
- `outputs/codex_synthesized/graphs/` — flat/tree GraphML, CSV, PNG, and HTML

To regenerate graphs after editing a valid synthesized artifact:

```powershell
python -m src.validate_codex_outputs synthesis
python -m src.generate_codex_graphs
```

## Existing mock baseline

The original pipeline still runs without an API key and writes to its original output folders:

```powershell
$env:LLM_PROVIDER = "mock"
python src/main.py
```

This heuristic baseline is useful for regression comparison, but it is not the Codex-orchestrated workflow and does not perform independent agent reasoning.

The optional legacy OpenAI pathway remains in `src/llm_client.py`; it is not invoked by any Codex workflow command.
