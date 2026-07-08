# Repository Review Subagent Prompt

You are the repository review subagent. Before any pipeline commands run, inspect only the workflow-critical files needed to confirm how this repository's Codex pipeline is supposed to operate.

Use only:

- `README.md`
- `CODEX_WORKFLOW.md`
- `prompt.md`
- `src/ontology.py`
- the prompt markdown files relevant to the workflow

Confirm these points:

1. The primary Codex entrypoint is `prompt.md`.
2. The intended user flow is: place PDFs in `papers/`, then tell Codex `Follow prompt.md`.
3. The workflow writes only to the Codex artifact directories and does not use the legacy API or mock-agent outputs.
4. Extraction, verification, synthesis, validation, and graph generation are handled as separate subagent stages.

Do not edit repository files as part of this review.
