# Phase 3C3 Implementation

Phase 3C3 adds an isolated explicit human-approval layer on top of the existing repaired-record and governed-promotion work. The new package is `src/engineering_knowledge_approval/`, with matching schemas, tests, outputs, and a single Phase 3 README link.

What it does:

- Builds a deterministic non-authoritative `HumanApprovalPacket` for the real recoil-pressure pilot from the repaired Phase 3B5 record and upstream Builder, Verifier, Controller, and C2 references.
- Writes a blank `HumanApprovalDecision` template that cannot validate as promotable until a human supplies reviewer identity, rationale, timestamp, exact confirmation text, and an authoritative flag.
- Rejects approval attempts that bypass blocking gaps, broaden applicability, drop required warnings, mismatch packet identity, or introduce synthetic approvals into real mode.
- Adapts valid approval decisions into the existing Phase 3B4 promotion-decision contract instead of bypassing the controller-facing promotion path.
- Uses the existing immutable Phase 3A5 graph materialization system for synthetic end-to-end validation.

Real-mode behavior:

- The pilot candidate remains `Temperature-dependent recoil pressure` (`ekr_eq_d7bc51d39e69`).
- The generated packet preserves the repaired record’s unresolved gaps, so real promotion remains blocked.
- The blank human decision template is intentionally rejected by validation and produces no new real graph version.
- Governed real-mode abstention remains unchanged.

Synthetic evaluation behavior:

- A clearly labeled synthetic approval fixture is created from the recoil-pressure candidate with synthetic-only applicability, warnings, and limitations.
- A completed synthetic approval decision is validated, converted into a promotion decision, and materialized into an isolated synthetic graph snapshot under `outputs/engineering_knowledge_approval/`.
- The synthetic graph is then exercised through Phase 3B1 retrieval, Phase 3B2 grounded answer generation, Phase 3C1 implementation proposal generation, Phase 3C2 implementation verification, and gated Streamlit governed execution.

Files added:

- `src/engineering_knowledge_approval/constants.py`
- `src/engineering_knowledge_approval/serialization.py`
- `src/engineering_knowledge_approval/validation.py`
- `src/engineering_knowledge_approval/diagnostics.py`
- `src/engineering_knowledge_approval/packet_builder.py`
- `src/engineering_knowledge_approval/adapter.py`
- `src/engineering_knowledge_approval/workflow.py`
- `src/engineering_knowledge_approval/__init__.py`
- `schemas/engineering_knowledge_approval/human_approval_packet.schema.json`
- `schemas/engineering_knowledge_approval/human_approval_decision.schema.json`
- `schemas/engineering_knowledge_approval/approval_result.schema.json`
- `tests/engineering_knowledge_approval/`

Narrow compatibility updates:

- `src/engineering_knowledge_graph/materializer.py` now preserves approval metadata on equation nodes.
- `src/engineering_graph_retrieval/indexing.py` exposes that approval metadata through the governed retrieval governance summary.
- `docs/phase3/README.md` adds the Phase 3C3 implementation link.

Protected behavior preserved:

- Legacy retrieval was not changed.
- Legacy grounded-answer behavior was not changed.
- Real governed abstention was not weakened.
- Prior Phase 3 outputs are not overwritten by the Phase 3C3 workflow.
- Synthetic approval artifacts are isolated from real mode by validation and by graph-root separation.

Rollback:

1. Remove `src/engineering_knowledge_approval/`.
2. Remove `schemas/engineering_knowledge_approval/`.
3. Remove `tests/engineering_knowledge_approval/`.
4. Remove `outputs/engineering_knowledge_approval/`.
5. Revert the two approval-metadata propagation edits in:
   - `src/engineering_knowledge_graph/materializer.py`
   - `src/engineering_graph_retrieval/indexing.py`
6. Remove the single `docs/phase3/README.md` link and this document.
