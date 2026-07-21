# Gap Analysis

## Comparison Matrix

| Dimension | Current repository | RAGraph | G-Retriever | Buehler ontologic multi-agent framework | Proposed target system |
|---|---|---|---|---|---|
| Knowledge storage format | JSON plus CSV/GraphML graph exports | Retrieved toy graphs plus graph model internals | Textual graph plus embeddings plus retrieved subgraph | Retrieved context, ontologic graphs, agent/tool context | Versioned engineering knowledge records plus graph projections |
| Graph structure | Flat `MultiDiGraph` plus explicit tree `DiGraph` plus hierarchy JSON | Query graph plus toy graphs | Text-attributed graph and retrieved connected subgraph | Ontological graphs plus agent workflows | Flat evidence graph plus governed engineering-knowledge records and context views |
| Retrieval unit | Node, then one-hop neighbors | Toy graph | Nodes and edges, then connected subgraph | Context fragments, ontological structures, expert-agent knowledge | Equation/model records, applicability facts, evidence, and connected support subgraph |
| Retrieval algorithm | TF-IDF cosine over node text; one-hop expansion | Similarity retrieval over toy-graph keys | Embedding similarity plus PCST connected subgraph | Mixed retrieval and agent-mediated retrieval | Hybrid lexical plus semantic retrieval with applicability filters and connected evidence expansion |
| Connected-subgraph retrieval | Minimal one-hop only | No comparable QA subgraph focus | Yes, core method | Conceptually yes, not formalized in one algorithm | Yes |
| Embeddings | Present in side module, not used in retrieval | Core | Core | Sometimes used | Optional short-term, likely useful long-term |
| Graph learning | No | Core | Uses graph encoder, but QA-centric | No GNN focus in accessible sections | Not short-term |
| Equation representation | Lightweight equation node metadata | Not engineering-equation-centric | Graph textualization, not engineering semantics | Rich engineering intent discussed conceptually | Full equation knowledge record with purpose, applicability, units, procedure, and verification |
| Physical meaning | Partial | Not central | Partial through node/edge text | Strongly emphasized | Required |
| Applicability representation | Weak | Not target focus | Weak | Strongly relevant conceptually | Required |
| Implementation knowledge | Weak | No | No | Strongly emphasized | Required |
| Verification knowledge | Weak | No | Hallucination mitigation only | Reviewer and expert critique | Required |
| Provenance | Paper/page/section only | Not target focus | Retrieved subgraph evidence | Strong emphasis on interpretability | Required and structured |
| Uncertainty | Minimal | Noise robustness in training | Some hallucination analysis | Strong concern about hallucination | Required |
| Contradiction handling | None | No | No | Reviewer role conceptually | Required |
| Graph updating | Direct artifact synthesis | No governance focus | No governance focus | No formal controller lifecycle | Controlled proposal/review/update lifecycle |
| Multi-agent orchestration | Documented Codex stages; no governed scientific roles yet | No | No | Core | Required, but staged in slowly |
| User-facing engineering workflows | Limited query answer over current graph | No | QA over textual graphs | Yes | Required |
| Distributed-agent readiness | No | No | No | Conceptually yes | Future-ready metadata and services only |

## Gap Classification

### Immediate requirements

1. Parallel engineering knowledge schema.
2. Explicit applicability representation.
3. Structured provenance and evidence records.
4. Verification status and lifecycle state.
5. Controlled graph-update proposal layer.
6. Retrieval that can filter by material, operating regime, and verification state.

### Near-term requirements

1. Connected evidence-subgraph retrieval.
2. Hybrid lexical plus semantic retrieval.
3. Builder proposal contract.
4. Implementer contract for missing-input detection and applicability warnings.
5. Verifier contract for units/dimensional/applicability checks.

### Later research opportunities

1. Learned graph-aware retrieval or reranking.
2. G-Retriever-like trainable graph encoder prompting.
3. RAGraph-style retrieval-augmented graph learning on scientific graphs.
4. Autonomous code-writing scientific subagents.
5. Distributed multi-device shared graph service.

### Unnecessary for this project right now

1. End-to-end graph foundation model training.
2. Full multi-agent autonomy with unsupervised graph writes.
3. Immediate vector database adoption if offline schema prototyping can proceed without it.

### Unresolved research questions

1. What is the canonical identity rule for equations across papers?
2. How should conflicting applicability statements coexist?
3. Should engineering implementation code live inside the graph, beside it, or only as referenced artifacts?
4. When does a verified implementation become authoritative graph knowledge vs merely a proposal?

## Most Important Gaps

1. The current graph stores "that something exists," but not enough of "why it matters" or "when it is valid."
2. Retrieval ranks lexical similarity, not scientific applicability.
3. There is no governance layer between candidate knowledge and authoritative knowledge.
4. The current grounded answer is retrieval-grounded, not physics-verified.
5. The current system has no formal Builder, Implementer, or Verifier contracts for engineering workflows.
