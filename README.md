# Agentic Mathematical Knowledge Graph Pipeline

Author: Paige Lim

This project builds flat and hierarchical Mathematical Knowledge Graphs from scientific PDFs. Its primary workflow uses Codex in VS Code as the orchestrator for a multi-subagent pipeline and requires no OpenAI API key. The original Python mock/API pipeline remains available unchanged as a baseline.

## Architecture

```text
PDFs -> deterministic paper packets
     -> Codex orchestrator (prompt.md)
     -> Subagent: repository review
     -> Subagent: packet preparation
     -> Subagent: extraction
     -> Subagent: verification
     -> Subagent: synthesis
     -> Subagent: validation
     -> Subagent: graph generation
```

The hierarchical graph is an actual directed tree:

```text
Paper -> Section -> Page -> Equation/Model
                         -> Inputs/Outputs/Assumptions/Phenomena/Evidence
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

1. Place the source PDFs in `papers/`.
2. Open the repository in VS Code.
3. Tell Codex: `Follow prompt.md`

`prompt.md` is the primary entrypoint for the no-API workflow. It tells Codex to review the repository, prepare packets, spawn focused subagents for extraction, verification, synthesis, validation, and graph generation, and keep each subagent's context clean by loading only the files needed for that stage. Full stage-by-stage commands and safeguards remain in [CODEX_WORKFLOW.md](CODEX_WORKFLOW.md).

### Output locations

- `outputs/codex_packets/` - deterministic inputs for all three core content agents
- `outputs/codex_extractions/` - Agent 1 JSON
- `outputs/codex_verified/` - Agent 2 JSON
- `outputs/codex_synthesized/synthesized_mkg.json` - Agent 3 JSON
- `outputs/codex_synthesized/graphs/` - flat/tree GraphML, CSV, PNG, and HTML

To regenerate graphs after editing a valid synthesized artifact:

```powershell
python -m src.validate_codex_outputs synthesis
python -m src.generate_codex_graphs
```

If older Codex artifacts were generated before the `equation_name` / `node_name`
schema update, migrate them in place before validating or regenerating graphs:

```powershell
python -m src.migrate_codex_display_labels
```

## Existing mock baseline

The original pipeline still runs without an API key and writes to its original output folders:

```powershell
$env:LLM_PROVIDER = "mock"
python src/main.py
```

This heuristic baseline is useful for regression comparison, but it is not the Codex-orchestrated workflow and does not perform independent agent reasoning.

The optional legacy OpenAI pathway remains in `src/llm_client.py`; it is not invoked by any Codex workflow command.
