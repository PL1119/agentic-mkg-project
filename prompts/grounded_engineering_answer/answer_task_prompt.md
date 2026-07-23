Given a validated `EngineeringAnswerRequest` and the referenced governed retrieval result:

1. Select only eligible governed support bundles.
2. Build answer claims only when they are supported by bundle evidence, graph nodes, graph edges, and provenance.
3. If required information is missing, say so explicitly.
4. If no approved governed knowledge is available, abstain honestly.
5. If the request is synthetic evaluation, label it clearly:

SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE

Output requirements:

- structured JSON only
- grounded claims for material scientific statements
- non-executable implementation guidance only
- no invented defaults
- no unsupported strengthening of applicability or recommendation state
