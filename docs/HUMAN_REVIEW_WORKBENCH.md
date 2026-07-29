# Human Review Workbench

Prepared from repository inspection on Wednesday, July 29, 2026.

## Purpose

The `Human Review Workbench` is the dedicated Streamlit mode for reviewing governed engineering candidates and submitting explicit human decisions.

It does not replace:

- `Legacy MKG Search`
- `Governed Engineering Assistant`

It also does not weaken approval provenance:

- AI and controller outputs remain recommendations only
- a human reviewer must type their own identity
- no real governed model is materialized until a valid human decision is submitted and validated

## Launch

Run:

```powershell
.\.venv\Scripts\streamlit.exe run app\streamlit_app.py
```

Then choose `Human Review Workbench`.

## Candidate loading

The workbench loads candidates from repository approval artifacts already present under:

- `outputs/engineering_knowledge_approval/real_review/packets/`
- `outputs/engineering_knowledge_approval/real_review/decision_templates/`
- `outputs/engineering_knowledge_approval/real_review/summaries/`

It uses the existing governed approval and transparency loaders rather than hard-coded model names.

## Queue behavior

The review queue displays:

- model name
- stable record ID
- modeled phenomenon
- source paper
- page and section
- controller recommendation
- lifecycle status
- unresolved blocker count
- evidence completeness
- review-packet availability
- decision-template availability

Supported filters:

- all pending candidates
- recommended approval
- recommended approval with limitations
- recommended rejection
- recommended revision
- insufficient evidence
- source paper
- physical phenomenon

Supported sorting:

- model name
- review readiness
- number of blockers
- source paper
- controller recommendation

## Evidence display

The detail view separates:

- direct quotation or exact evidence
- paraphrased evidence
- inferred metadata
- missing information

The workbench does not present inferred metadata as source-supported fact.

## Human decision workflow

The reviewer first browses the evidence and packet details.

Then the reviewer enters:

- reviewer name
- reviewer role
- review date
- decision
- rationale

Conditional fields:

- accepted limitations for `APPROVE_WITH_LIMITATIONS`
- requested revisions for `REQUEST_REVISION`
- comments

After previewing the decision, the reviewer must confirm:

`I confirm that I am the human reviewer making this decision and that I have reviewed the displayed evidence.`

Only after that confirmation may the decision be submitted.

## Validation rules

Implemented validation rules include:

- reviewer name is required
- reviewer role is required
- review date is required
- rationale is required
- automated reviewer identities are rejected
- `APPROVE` cannot bypass unresolved blocking issues
- `APPROVE_WITH_LIMITATIONS` requires explicit limitations
- `APPROVE_WITH_LIMITATIONS` must preserve the required warnings for a promotion-eligible limited-approval option
- `REQUEST_REVISION` requires at least one requested revision
- duplicate active decisions for the same candidate are rejected
- submission confirmation is required

## Materialization behavior

Decision outcomes:

- `APPROVE`
  - eligible only when current governance validation permits unrestricted approval
- `APPROVE_WITH_LIMITATIONS`
  - may materialize a governed graph version if the approved limitations match a promotion-eligible limited approval option
- `REJECT`
  - records the decision and rationale but does not materialize the model
- `REQUEST_REVISION`
  - records the decision and requested revisions but does not materialize the model

No decision on one candidate changes another candidate's lifecycle state.

## Lifecycle transitions

Supported lifecycle states:

- `PENDING`
- `APPROVED`
- `REJECTED`
- `REVISION_REQUESTED`

## Audit behavior

Every submission attempt appends an event to:

- `outputs/engineering_knowledge_approval/real_review/audit/human_decision_events.jsonl`

Each event includes:

- event ID
- candidate ID
- previous lifecycle state
- new lifecycle state
- reviewer name
- reviewer role
- decision
- timestamp
- decision artifact path
- graph version created, if any
- success or failure
- validation result
- error summary, if any

## Recovery from failed submission

If submission fails:

1. read the validation or workflow error shown in the workbench
2. correct reviewer fields, limitations, revisions, or confirmation as needed
3. preview the decision again
4. resubmit only after the validation issues are resolved

Browsing the workbench alone does not mutate repository state.

## Testing an approved model

After a legitimate human approval creates a governed graph snapshot, switch to `Governed Engineering Assistant` and run a relevant engineering query.

Expected effects:

- the approved model becomes retrieval-eligible
- accepted limitations remain attached to governed retrieval and the grounded answer
- pending models remain informational only
- rejected and revision-requested models remain excluded from approved governed answers
