# Phase 3C4 Implementation

Phase 3C4 adds a read-only governed-transparency layer that makes real pending engineering candidates visible in Streamlit when the governed graph still has zero approved models. The authoritative governed answer path is unchanged: real mode still abstains with `NO_APPROVED_KNOWLEDGE`, does not execute numerical prediction, does not fall back to legacy retrieval, and does not treat pending or synthetic records as approved knowledge.

What it adds:

- A new read-only package, `src/governed_transparency/`, for deterministic candidate loading, conservative relevance ranking, workflow-trace assembly, isolated JSON writing, and protected-file checksum snapshots.
- Two Streamlit component helpers, `app/streamlit_components/pending_candidate_view.py` and `app/streamlit_components/workflow_trace_view.py`, so the pending-candidate UI stays out of the production retrieval and answer builders.
- Governed-query controls for `maximum_pending_candidates`, `pending_status_filter`, and a default-enabled `show_pending_knowledge` toggle when the graph has no approved models.
- Isolated transparency session artifacts under `outputs/governed_transparency/streamlit_sessions/`.

Exact pending-candidate source hierarchy:

1. `outputs/engineering_knowledge_approval/real_review/packets/*.json`
2. `outputs/engineering_knowledge_repair/review_packets/*.json`
3. `outputs/engineering_knowledge_promotion/audits/*.json`
4. `outputs/engineering_knowledge_graph/pending/pending_items.json`

Selection and safety rules:

- Real mode only: `load_pending_candidates(..., data_mode="REAL")` returns candidates only from real artifacts.
- Synthetic exclusion: the loader scans the real approval-packet root and real graph pending items only; it does not read `synthetic_evaluation` trees for normal governed display.
- Authoritative abstention preserved: `execute_governed_query(...)` still builds the same governed answer first, then adds transparency only if `accepted_model_count == 0`, `data_mode == REAL`, and `show_pending_knowledge` is enabled.
- Deterministic ranking: candidates are ranked by query-token overlap, exact candidate-name match, upstream review-stage availability, evidence-ID count, provenance completeness, and potential-suitability signal, then tie-broken by controller decision, candidate name, and candidate ID.

What the Streamlit user now sees:

- The existing authoritative governed answer summary, including the abstention reason and governance limitations.
- A new `Pending Engineering Candidates` section when no approved model exists and relevant real pending records are available.
- Explicit non-approval labels on each candidate: `Pending`, `Not approved`, `Informational only`, and `Human review required`.
- Structured source, evidence, missing-information, and limitation fields only when those fields actually exist.
- A compact seven-stage workflow trace:
  `Builder -> Engineering Knowledge Verifier -> Controller -> Repair -> Implementer -> Implementation Verifier -> Human Approval`
- A `Why this candidate is pending` expander and a `Suggested next steps` section derived only from structured upstream findings.

Concise diagnostic report:

- Real governed probe on July 24, 2026:
  - authoritative outcome: `NO_APPROVED_KNOWLEDGE`
  - approved model count: `0`
  - pending candidates surfaced: `3`
  - top candidate: `Temperature-dependent recoil pressure`
  - transparency artifacts written: summary JSON and candidate JSON
- Protected-file checksum comparison:
  - snapshot scope: governed graph outputs, governed retrieval outputs, governed answer outputs, production engineering graph/retrieval/answer packages, and the two Streamlit orchestration files
  - result during implementation validation: no protected graph artifact mutations were introduced by the Phase 3C4 governed-query tests; transparency artifacts were isolated to the new transparency root or temporary test directories

Manual verification checklist:

1. Open Streamlit and switch to `Governed Engineering Assistant`.
2. Submit a real governed query while the accepted governed-model count remains zero.
3. Confirm the authoritative answer still abstains and clearly states that no Controller-approved model is available.
4. Confirm the page does not fall back to legacy MKG retrieval or execute a numerical engineering prediction.
5. Confirm a `Pending Engineering Candidates` section appears below the authoritative abstention.
6. Confirm each card shows only real pending candidates and includes non-approval labels.
7. Confirm the source paper/page/section/chunk fields appear when available.
8. Confirm the workflow trace ordering is Builder, Verifier, Controller, Repair, Implementer, Implementation Verifier, Human Approval.
9. Confirm `Why this candidate is pending` reflects existing controller/verifier findings and does not invent new evidence.
10. Confirm disabling `Show pending candidates` hides the pending section without changing the authoritative abstention.

Files added:

- `src/governed_transparency/__init__.py`
- `src/governed_transparency/candidate_loader.py`
- `src/governed_transparency/candidate_models.py`
- `src/governed_transparency/candidate_ranking.py`
- `src/governed_transparency/candidate_trace.py`
- `src/governed_transparency/diagnostics.py`
- `src/governed_transparency/serialization.py`
- `app/streamlit_components/pending_candidate_view.py`
- `app/streamlit_components/workflow_trace_view.py`
- `tests/governed_transparency/test_candidate_transparency.py`
- `tests/streamlit_phase3/test_pending_candidate_transparency.py`

Files modified:

- `app/streamlit_app.py`
- `app/streamlit_engineering.py`
- `app/streamlit_components/__init__.py`
- `app/streamlit_components/engineering_query_form.py`
- `docs/phase3/README.md`

Rollback:

1. Remove `src/governed_transparency/`.
2. Remove the two new Streamlit component helpers.
3. Remove the two new test modules.
4. Remove the new `outputs/governed_transparency/` artifacts if desired.
5. Revert the governed-query and governed-UI edits in `app/streamlit_engineering.py`, `app/streamlit_app.py`, `app/streamlit_components/__init__.py`, and `app/streamlit_components/engineering_query_form.py`.
6. Remove this document and its `docs/phase3/README.md` link.
