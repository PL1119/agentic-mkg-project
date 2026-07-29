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

## Retrieval Layer

The repository now includes a first-pass graph retrieval layer that searches the synthesized flat MKG with deterministic TF-IDF cosine similarity and expands each hit by one graph hop.

Run a query like this:

```powershell
python -m src.graph_retrieval --query "How is recoil pressure modeled?" --top-k 5 --html
```

Retrieval reads the existing flat graph artifacts in `outputs/codex_synthesized/graphs/`, enriches equation/model nodes from `outputs/codex_synthesized/synthesized_mkg.json`, and writes JSON plus an optional interactive HTML subgraph under `outputs/retrieval/`.

This retrieval stage now also has a deterministic grounded-answer layer. Retrieval still does not change ranking, graph generation, extraction, verification, or synthesis. The grounded-answer step works only from the retrieved nodes, retrieved edges, and retrieved metadata already present in the retrieval result, and it writes answer artifacts under `outputs/answers/`.

The deterministic fallback is deliberately compatible with a future no-API Answer Agent contract defined in:

- `prompts/answer_agent.md`
- `schemas/answer.schema.json`

If retrieval support is weak or empty, the answer layer returns an explicit insufficient-evidence result instead of guessing.

## Local UI

After installing dependencies, launch the local retrieval interface with:

```powershell
.\.venv\Scripts\streamlit.exe run app\streamlit_app.py
```

This Streamlit app now has three clearly separated modes:

- `Legacy MKG Search`
- `Governed Engineering Assistant`
- `Human Review Workbench`

The legacy retrieval behavior remains unchanged. The governed assistant remains read-only with respect to human approval. The Human Review Workbench is the only in-app path for browsing review packets and submitting a validated human decision.

For every query, the app now:

- writes retrieval artifacts under `outputs/retrieval/`
- writes grounded-answer artifacts under `outputs/answers/`
- validates that cited node IDs, equations, edges, provenance, and confidence remain grounded in the retrieval result
- falls back to an explicit insufficient-evidence answer when retrieved support is too weak

Confidence in the answer layer is retrieval-support confidence only. It is not a claim of scientific truth.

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

## Governed approval milestone

The repository also contains a governed engineering path for reviewed scientific models. Repository artifacts currently show three real reviewed candidates packaged for human review:

- `Temperature-dependent recoil pressure`
- `Effective absorptivity model`
- `Porosity response surface`

Their current governed state is:

- verified
- controller-recommended
- packaged for human review
- `AWAITING_HUMAN_APPROVAL`
- not materialized into the active approved graph

The current enforced path is:

```text
verified engineering record
-> builder candidate
-> verifier assessment
-> controller recommendation
-> human review packet
-> AWAITING_HUMAN_APPROVAL
-> explicit human decision
-> graph materialization
-> governed retrieval
-> grounded answer
```

To generate the real review packet and blank decision template:

```powershell
.\.venv\Scripts\python.exe -m src.engineering_knowledge_approval.workflow generate-real-review
```

That command now generates one pending review packet set per governed-review-ready real candidate and writes an automatic repository summary to:

- `outputs/engineering_knowledge_approval/real_review/summaries/approval_status_summary.json`
- `outputs/engineering_knowledge_approval/real_review/summaries/approval_status_summary.md`

To apply a completed human decision file:

```powershell
.\.venv\Scripts\python.exe -m src.engineering_knowledge_approval.workflow apply-human-decision --decision-file <path-to-completed-decision-json>
```

Each candidate now has an independent lifecycle derived from repository artifacts:

- pending
- approved
- rejected
- revision requested

Only an explicit human `APPROVE` or `APPROVE_WITH_LIMITATIONS` decision can materialize governed knowledge for that specific candidate. Controller recommendations and automated reviewer identities are rejected. See [docs/REAL_GOVERNED_MODEL_TRACE.md](docs/REAL_GOVERNED_MODEL_TRACE.md).

## Human Review Workbench

Launch the app with:

```powershell
.\.venv\Scripts\streamlit.exe run app\streamlit_app.py
```

Then switch to `Human Review Workbench`.

The workbench:

- loads pending governed-review candidates from repository approval artifacts
- displays review queue filters and per-candidate scientific details
- renders stored equations directly when possible
- preserves the human-only approval architecture
- validates reviewer identity, rationale, decision type, and confirmation before submission
- writes append-only audit events for submission attempts

The workbench does not:

- auto-approve any model
- create a real reviewer identity
- materialize any model merely by opening the interface

See [docs/HUMAN_REVIEW_WORKBENCH.md](docs/HUMAN_REVIEW_WORKBENCH.md) for the full workflow.
