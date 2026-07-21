# Agent Architecture

This design keeps all new agent outputs non-authoritative by default. Only the Graph Update Controller can authorize authoritative graph-state changes.

## 1. Builder Agent

### Responsibility

- Ingest one or more papers incrementally.
- Preserve paper/chunk provenance.
- Extract "what, how, why, and applicability" into structured proposal records.
- Detect likely duplicates.
- Emit graph-update proposals only.

### Input schema

```json
{
  "task_id": "string",
  "paper_refs": ["string"],
  "source_mode": "page|math_chunk",
  "paper_artifacts": ["string"],
  "existing_index_refs": ["string"]
}
```

### Output schema

```json
{
  "task_id": "string",
  "proposals": [],
  "duplicate_candidates": [],
  "extraction_notes": [],
  "confidence_notes": []
}
```

### Allowed tools

- Read paper artifacts
- Read existing graph/index
- Read schema definitions
- No direct production graph writes

### Graph permissions

- Read: yes
- Write: no authoritative writes
- Proposal write: yes

### Required provenance

- Every extracted record must cite:
  - paper
  - page
  - evidence text or image-backed chunk
  - source chunk/page identifier if applicable

### Failure behavior

- If evidence is too weak, emit no proposal or emit `insufficient_support` note.

### Retry behavior

- Retry extraction on chunk/page granularity only.

### Confidence behavior

- Confidence is advisory only and never substitutes for evidence.

### Authoritativeness

- Output is proposal-only.

## 2. Implementer Agent

### Responsibility

- Interpret a user engineering request.
- Identify target quantities/tasks.
- Retrieve candidate equations/models/procedures.
- Compare alternatives.
- Identify missing inputs and unsupported conditions.
- Produce implementation plans, pseudocode, or code with applicability warnings.

### Input schema

```json
{
  "request_id": "string",
  "user_query": "string",
  "user_context": {},
  "retrieval_context": {},
  "policy": {
    "allow_code": true
  }
}
```

### Output schema

```json
{
  "request_id": "string",
  "status": "complete|needs_information|unsupported",
  "target_quantities": [],
  "candidate_models": [],
  "selected_model": {},
  "missing_information": [],
  "applicability_warnings": [],
  "implementation_plan": [],
  "proposed_code_artifacts": [],
  "provenance": []
}
```

### Allowed tools

- Read graph/index
- Read verified procedures and evidence
- Optional local code-generation tools in later phases

### Graph permissions

- Read: yes
- Write: proposal-only via UpdateProposal objects if new structured knowledge is discovered

### Required provenance

- Every selected or rejected model must cite supporting evidence and verification status.

### Failure behavior

- Must refuse silent model selection when applicability is uncertain.

### Retry behavior

- May request more user information and rerun retrieval/ranking.

### Confidence behavior

- Must expose confidence and limitations explicitly.

### Authoritativeness

- Output is not authoritative graph knowledge.

## 3. Verifier Agent

### Responsibility

- Independently assess transcription, definitions, units, dimensional consistency, assumptions, applicability, regime suitability, code correctness, numerical behavior, and evidence sufficiency.

### Input schema

```json
{
  "verification_id": "string",
  "subject_record": {},
  "supporting_evidence": [],
  "implementation_artifacts": [],
  "user_context": {}
}
```

### Output schema

```json
{
  "verification_id": "string",
  "subject_id": "string",
  "status": "verified|verified_with_limitations|insufficient_information|outside_supported_domain|contradicted|implementation_error",
  "checks": [],
  "limitations": [],
  "required_followups": [],
  "provenance": []
}
```

### Allowed tools

- Read graph/index
- Read source evidence
- Read implementation/code artifacts
- Later optional symbolic/unit/numeric check tools

### Graph permissions

- Read: yes
- Write: verification-result nodes and proposal recommendations only

### Required provenance

- Must tie every judgment to evidence, derived check, or implementation artifact.

### Failure behavior

- If information is insufficient, must return `insufficient_information`.

### Retry behavior

- Can request more evidence, missing units, missing BC/IC details, or missing parameter definitions.

### Confidence behavior

- Confidence reflects verification completeness, not scientific certainty.

### Authoritativeness

- Verification output becomes authoritative only after controller acceptance.

## 4. Graph Update Controller

### Responsibility

- Accept structured proposals.
- Validate schema.
- Require provenance.
- Check duplicates.
- Detect conflicts.
- Route to review.
- Approve, reject, contest, defer, deprecate.
- Preserve version history and rollback path.

### Input schema

```json
{
  "proposal_id": "string",
  "proposal": {},
  "supporting_evidence": [],
  "duplicate_candidates": [],
  "conflict_candidates": [],
  "verification_results": []
}
```

### Output schema

```json
{
  "proposal_id": "string",
  "decision": "approved|rejected|contested|deferred",
  "decision_notes": [],
  "created_records": [],
  "superseded_records": [],
  "rollback_ref": "string"
}
```

### Allowed tools

- Schema validation
- Graph index lookup
- Version store
- Audit log

### Graph permissions

- Read: yes
- Write: yes, authoritative

### Required provenance

- Mandatory for all accepted updates.

### Failure behavior

- Reject malformed or ungrounded proposals.

### Retry behavior

- May return proposal for revision with targeted feedback.

### Confidence behavior

- Does not rely on confidence alone; requires evidence and review state.

### Authoritativeness

- This is the only authoritative write path.

## 5. Query Planner / Orchestrator

Justification:

- Needed once retrieval becomes multi-stage and engineering requests require decomposition.

### Responsibility

- Route work among retrieval, Implementer, and Verifier.
- Decide whether a request is:
  - direct answerable
  - needs more information
  - requires verification pass
  - requires proposal submission

### Output

- Execution plan, not scientific content.

### Authoritativeness

- Non-authoritative.

## 6. Recommended Permission Model

| Component | Graph read | Graph write | Proposal write | Verification write |
|---|---|---|---|---|
| Builder | Yes | No | Yes | No |
| Implementer | Yes | No | Yes | No |
| Verifier | Yes | No | No | Yes |
| Query Planner | Yes | No | No | No |
| Graph Update Controller | Yes | Yes | Yes | Yes |
