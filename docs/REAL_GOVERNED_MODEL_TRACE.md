# Real Governed Model Trace

Prepared from repository inspection on Wednesday, July 29, 2026.

## Scope

This trace covers the real temperature-dependent recoil-pressure engineering model and records the current multi-model governed-review baseline around it.

## Current status

- Stable record ID: `ekr_eq_d7bc51d39e69`
- Model name: `Temperature-dependent recoil pressure`
- State: verified, controller-recommended, packaged for human review, awaiting explicit human approval
- Approval status: `AWAITING_HUMAN_APPROVAL`
- Materialization status: not materialized into the active approved graph
- Governed retrieval status in real mode: no approved answer; pending knowledge may be shown separately

Other currently packetized real governed-review candidates discovered from repository artifacts on Wednesday, July 29, 2026:

- `ekr_model_da243e9d3b62` - `Effective absorptivity model`
- `ekr_model_e9d8ea42bf35` - `Porosity response surface`

The Streamlit application now also contains a first in-app `Human Review Workbench` for these packetized candidates. The workbench remains a thin interface over the same repository approval packets, templates, validation rules, and explicit human-decision workflow described here.

## Required architecture

The enforced path is:

`verified engineering record -> builder candidate -> verifier assessment -> controller recommendation -> human review packet -> AWAITING_HUMAN_APPROVAL -> explicit human decision -> graph materialization -> governed retrieval -> grounded answer`

Controller recommendations may be:

- `RECOMMEND_APPROVE`
- `RECOMMEND_APPROVE_WITH_LIMITATIONS`
- `RECOMMEND_REJECT`
- `RECOMMEND_REVISION`

Only an explicit human decision artifact may produce:

- `APPROVE`
- `APPROVE_WITH_LIMITATIONS`
- `REJECT`
- `REQUEST_REVISION`

## Real recoil-pressure packet

The real packet is generated at:

- `outputs/engineering_knowledge_approval/real_review/packets/temperature_dependent_recoil_pressure_approval_packet.json`
- `outputs/engineering_knowledge_approval/real_review/packets/temperature_dependent_recoil_pressure_approval_packet.md`

The packet includes:

- stable record ID and model name
- equation text
- source paper, page, section, passage, and evidence IDs
- variables and definitions
- physical meaning
- assumptions and applicability
- verifier findings
- controller recommendation
- unresolved limitations
- an explicit warning that numerical use is not currently supported
- available human decisions
- blank human decision fields

The same review-artifact pattern now exists for all three currently review-ready real candidates under:

- `outputs/engineering_knowledge_approval/real_review/packets/`
- `outputs/engineering_knowledge_approval/real_review/decision_templates/`
- `outputs/engineering_knowledge_approval/real_review/reviewer_checklists/`
- `outputs/engineering_knowledge_approval/real_review/blockers/`
- `outputs/engineering_knowledge_approval/real_review/approve_with_limitations_options/`
- `outputs/engineering_knowledge_approval/real_review/summaries/approval_status_summary.json`

Current controller recommendation:

- `RECOMMEND_APPROVE_WITH_LIMITATIONS`

Recommended limitations:

- source-scoped LPBF/SPH context only
- no generalization to uncited materials or regimes
- no numerical prediction until units, boundary conditions, initial conditions, and validity ranges are completed

## Human-only approval workflow

1. Generate or refresh the real review artifacts:

```powershell
.\.venv\Scripts\python.exe -m src.engineering_knowledge_approval.workflow generate-real-review
```

This command now generates every currently eligible real pending review packet rather than only the recoil-pressure packet.

2. Open the blank decision template:

- `outputs/engineering_knowledge_approval/real_review/decision_templates/temperature_dependent_recoil_pressure_blank_decision.json`

3. A human reviewer completes:

- `reviewer_name`
- `reviewer_role`
- `decision`
- `rationale`
- `approved_limitations`
- required confirmation fields

4. Validate and apply the completed human decision:

```powershell
.\.venv\Scripts\python.exe -m src.engineering_knowledge_approval.workflow apply-human-decision --decision-file <path-to-completed-decision-json>
```

5. Only a valid human `APPROVE` or `APPROVE_WITH_LIMITATIONS` decision can create a versioned governed graph snapshot.

The workbench uses the same rule set, but it separates:

1. browsing review evidence
2. editing the decision form
3. explicit confirmation and submission

## Invalidated approval path

An earlier AI-generated final approval artifact for this real model was invalidated because it recorded an automated reviewer identity instead of an explicit human approver.

That invalid path must not be treated as scientific approval, and the real model must remain pending until a human decision artifact is supplied.

## Enforcement

The current implementation rejects:

- blank human decision templates
- controller recommendations without human approval
- automated reviewer identities such as `Codex`, `AI`, `automated reviewer`, and `system`
- rejected or revision-requested records for graph entry

The current implementation preserves:

- legacy MKG retrieval
- deterministic flat and hierarchical graph generation
- Streamlit governed pending-knowledge transparency
- deterministic grounded-answer behavior

The current implementation also exposes repository-derived multi-model status counts for:

- pending review
- approved decisions
- rejected decisions
- revision requested decisions
- materialized approved models

It also records append-only human decision audit events under:

- `outputs/engineering_knowledge_approval/real_review/audit/`
