# Open Research Questions

These questions remain unresolved and should be answered before production implementation decisions are locked.

## Questions Requiring PI Input

1. Canonical equation identity:
   - When two papers present algebraically similar equations with different symbols or assumptions, should they be treated as the same model family or separate authoritative records?

2. Applicability granularity:
   - How fine-grained should operating-regime encoding be in Phase 3:
     - free text only
     - structured ranges only where available
     - mandatory typed regime fields

3. Units policy:
   - Should units be mandatory for authoritative acceptance whenever a quantity is implementation-relevant, or merely recommended?

4. Verification threshold:
   - What evidence is sufficient to move a record from `proposed` to `verified` vs `verified_with_limitations`?

5. Human review policy:
   - Which update classes must always require human approval:
     - new equation/model
     - changed applicability range
     - contradiction/deprecation
     - implementation procedure

6. Domain scope for initial rollout:
   - Which scientific domains are in-scope for first implementation:
     - LPBF only
     - broader additive manufacturing
     - mechanics/materials more broadly

7. Implementer output scope:
   - May the Implementer emit executable code in early phases, or only plans/pseudocode?

8. Verifier scope:
   - Is dimensional analysis a required early capability, or can it begin as a documented future check?

9. Retrieval answer policy:
   - When the system retrieves a likely relevant equation but lacks applicability evidence, should it:
     - refuse to answer
     - answer with explicit limitations
     - ask follow-up questions first

10. Central-service trajectory:
   - Should future multi-device collaboration be planned around a single central authority from the start, or should the project intentionally remain local-first for several phases?

## Research Questions Not Blocking The First Milestone

1. Whether semantic embeddings materially improve engineering retrieval over strong lexical plus structured filtering.
2. Whether connected-subgraph optimization is worth its complexity relative to bounded support-bundle assembly.
3. Whether later graph-learning approaches would outperform rule-based or hybrid retrieval for engineering tasks.
4. How to represent contradiction families across papers in a way that remains usable for engineers.
