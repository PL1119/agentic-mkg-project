# Phase 3 Design Package

This directory contains the Phase 3 audit and architecture-design artifacts for the repository as it exists on July 21, 2026.

Recommended reading order:

1. `CURRENT_SYSTEM_AUDIT.md`
2. `REFERENCE_PAPER_ANALYSIS.md`
3. `GAP_ANALYSIS.md`
4. `ENGINEERING_KNOWLEDGE_SCHEMA.md`
5. `AGENT_ARCHITECTURE.md`
6. `GRAPH_RAG_DESIGN.md`
7. `DISTRIBUTED_COLLABORATION_DESIGN.md`
8. `PHASE3_ROADMAP.md`
9. `OPEN_RESEARCH_QUESTIONS.md`
10. `PHASE3A1_IMPLEMENTATION.md`
11. `PHASE3A2_IMPLEMENTATION.md`
12. `PHASE3A3_IMPLEMENTATION.md`
13. `PHASE3A4_IMPLEMENTATION.md`
14. `PHASE3A5_IMPLEMENTATION.md`
15. `PHASE3B1_IMPLEMENTATION.md`
16. `PHASE3B2_IMPLEMENTATION.md`
17. `PHASE3B3_IMPLEMENTATION.md`
18. `PHASE3B4_IMPLEMENTATION.md`
19. `PHASE3B5_IMPLEMENTATION.md`
20. `PHASE3C1_IMPLEMENTATION.md`
21. `PHASE3C2_IMPLEMENTATION.md`
22. `PHASE3C3_IMPLEMENTATION.md`
23. `PHASE3C4_IMPLEMENTATION.md`

Document summary:

- `CURRENT_SYSTEM_AUDIT.md`: Code-backed audit of storage, graphs, retrieval, agents, and workflow boundaries.
- `REFERENCE_PAPER_ANALYSIS.md`: Paper-by-paper analysis of RAGraph, G-Retriever, and the Buehler ontologic multi-agent framework, limited to genuinely accessible PDF content.
- `GAP_ANALYSIS.md`: Comparison matrix across the current repo, the three papers, and the proposed target system.
- `ENGINEERING_KNOWLEDGE_SCHEMA.md`: Minimal ontology and lifecycle for representing the PI's "what, how, why, and when" requirement.
- `AGENT_ARCHITECTURE.md`: Formal contracts for Builder, Implementer, Verifier, Graph Update Controller, and orchestration.
- `GRAPH_RAG_DESIGN.md`: Target retrieval architecture options, tradeoffs, and recommendation.
- `DISTRIBUTED_COLLABORATION_DESIGN.md`: High-level future design for multi-device shared scientific knowledge.
- `PHASE3_ROADMAP.md`: Safe phased rollout plan that preserves current behavior.
- `OPEN_RESEARCH_QUESTIONS.md`: Unresolved questions that still need PI decisions.
- `PHASE3A1_IMPLEMENTATION.md`: The isolated implementation details for the first approved milestone, including data contracts, lifecycle rules, validation, and rollback boundaries.
- `PHASE3A2_IMPLEMENTATION.md`: The isolated implementation details for the offline Builder prototype, including packet generation, parsing, proposal conversion, diagnostics, and rollback boundaries.
- `PHASE3A3_IMPLEMENTATION.md`: The isolated implementation details for the offline Verifier prototype, including proposal-anchored packet generation, category review, lifecycle recommendations, diagnostics, and rollback boundaries.
- `PHASE3A4_IMPLEMENTATION.md`: The isolated implementation details for the offline Controller prototype, including reviewed-proposal packet generation, deterministic graph-action recommendations, diagnostics, and rollback boundaries.
- `PHASE3A5_IMPLEMENTATION.md`: The isolated implementation details for governed engineering-knowledge graph materialization, including change plans, versioned snapshots, audit stores, traceability, and the read-only future-consumer API.
- `PHASE3B1_IMPLEMENTATION.md`: The isolated implementation details for governed engineering graph retrieval, including query parsing, ruled scoring, applicability, connected support bundles, diagnostics, and legacy-comparison boundaries.
- `PHASE3B2_IMPLEMENTATION.md`: The isolated implementation details for grounded engineering answer generation, including request and answer contracts, grounded-claim validation, conservative recommendation behavior, diagnostics, and legacy-answer comparison.
- `PHASE3B3_IMPLEMENTATION.md`: The isolated implementation details for dual-mode Streamlit integration, including governed-mode routing, empty-graph behavior, answer rendering, session-state isolation, and UI regression boundaries.
- `PHASE3B4_IMPLEMENTATION.md`: The isolated implementation details for real engineering-knowledge review and governed promotion, including proposal audits, PI review packets, explicit-approval policy, immutable promotion planning, checksum protection, and abstention-first validation.
- `PHASE3B5_IMPLEMENTATION.md`: The isolated implementation details for evidence repair and human approval preparation, including trusted-source replay, support labeling, non-authoritative repaired records, review packets, approval templates, and rollback boundaries.
- `PHASE3C1_IMPLEMENTATION.md`: The isolated implementation details for the Agent-Implementer layer, including intent analysis, governed-model gating, implementation proposals, manual orchestration packets, synthetic evaluation, and rollback boundaries.
- `PHASE3C2_IMPLEMENTATION.md`: The isolated implementation details for the Engineering Implementation Verifier, including packet construction, implementation-level scientific checks, revision-request artifacts, checksum auditing, and rollback boundaries.
- `PHASE3C3_IMPLEMENTATION.md`: The isolated implementation details for explicit human approval and governed engineering-knowledge promotion, including real approval packets, blank decision templates, synthetic approval-path validation, immutable graph promotion, and rollback boundaries.
- `PHASE3C4_IMPLEMENTATION.md`: The isolated implementation details for governed pending-candidate transparency, including real-artifact source hierarchy, deterministic ranking, read-only Streamlit display, isolated transparency artifacts, checksum validation, and rollback boundaries.

Scope guardrails followed in this design package:

- No production Python code was modified.
- No production prompts were modified.
- No extraction schemas were modified.
- No graph generation behavior was modified.
- No retrieval behavior was modified.
- No tests were modified.
- No outputs were regenerated.
