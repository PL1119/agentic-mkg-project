# Phase 3B5 Implementation

Phase 3B5 adds an isolated evidence-repair workflow under `src/engineering_knowledge_repair/`.

## Architecture

- `source_loader.py` loads the trusted source chain for the three pilot candidates without touching production graph artifacts.
- `repair.py` builds deterministic repair packets, repaired non-authoritative records, and readiness assessments.
- `review_packet.py` produces Markdown and JSON packets for PI or reviewer inspection.
- `approval_template.py` emits blank human-decision templates only.
- `workflow.py` writes isolated outputs under `outputs/engineering_knowledge_repair/` and verifies protected-file checksum stability before and after the run.

## Evidence Hierarchy

The workflow prefers source material in this order:

1. original paper text with page provenance
2. mathematical chunk artifacts with page provenance
3. verified extraction artifacts
4. Builder and Verifier artifacts for identity and traceability
5. prior inferred descriptions only as non-direct context

No inferred statement is treated as direct evidence.

## Support Labels

Every repaired scientific field is labeled as one of:

- `DIRECT`
- `PARAPHRASED`
- `INFERRED`
- `UNKNOWN`
- `NOT_APPLICABLE`

`INFERRED` fields carry an explicit rationale and human-confirmation warning.

## Candidate Findings

### Temperature-dependent recoil pressure

- Repaired equation identity, variable list, assumptions, applicability context, and implementation sequence.
- Left units, validity bounds, invalidity conditions, and boundary-condition details unresolved.

### Effective absorptivity model

- Repaired normalized-symbol definitions, direct applicability to transition/keyhole regimes, material context, and thermal-model dependency.
- Left full validity bounds and some unit details unresolved.

### Porosity response surface

- Repaired coded-variable mapping, empirical/OLS basis, CP titanium context, and extrapolation caution.
- Left physical-parameter ranges and coded-variable units unresolved.

## Human Review Workflow

Outputs are written to:

- `outputs/engineering_knowledge_repair/packets/`
- `outputs/engineering_knowledge_repair/repaired_records/`
- `outputs/engineering_knowledge_repair/review_packets/`
- `outputs/engineering_knowledge_repair/readiness/`
- `outputs/engineering_knowledge_repair/diagnostics/`
- `outputs/engineering_knowledge_repair/approval_templates/`
- `outputs/engineering_knowledge_repair/review_reports/`

The repaired records remain `authoritative: false`, require human review, and do not create a graph version.

## Rollback

To roll back Phase 3B5 only, remove:

- `src/engineering_knowledge_repair/`
- `schemas/engineering_knowledge_repair/`
- `tests/engineering_knowledge_repair/`
- `outputs/engineering_knowledge_repair/`
- `docs/phase3/PHASE3B5_IMPLEMENTATION.md`

## Promotion Gate

The next step after B5 should be explicit human approval review, not automatic promotion. No record should move into the governed graph until a reviewer completes a decision packet and accepts the remaining limitations.
