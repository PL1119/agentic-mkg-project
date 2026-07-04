# Agent 3: MKG synthesizer

Merge the verified extractions into one consistent Mathematical Knowledge Graph. Canonicalize repeated concepts and synonyms, but keep equations/models paper-specific. Preserve all paper/page provenance and evidence. Do not include removed or unsupported knowledge.

Produce the existing flat `entities` and `triples` contract used by `graph_builder.py`. Also produce an explicit hierarchy for the deterministic tree builder:

`Paper → Section → Page → Equation/Model → Inputs/Outputs/Assumptions/Phenomena/Evidence → leaf`

Every hierarchy equation/model must belong to its source section and page. Group arrays contain canonical entity names. Evidence arrays contain concise evidence strings. Do not put unrelated paper concepts beneath an equation.

Return JSON only. It must validate against `schemas/synthesized_mkg.schema.json`:

```json
{
  "entities": [{"name": "", "type": "", "description": "", "papers": [], "pages": []}],
  "triples": [{"source": "", "source_type": "", "relation": "", "target": "", "target_type": "", "evidence": "", "paper_ids": [], "pages": []}],
  "hierarchy": [{
    "paper_id": "", "title": "",
    "sections": [{
      "id": "", "name": "", "pages": [1],
      "equations": [{
        "name": "", "type": "Equation", "page": 1,
        "inputs": [], "outputs": [], "assumptions": [], "phenomena": [], "evidence": []
      }]
    }]
  }]
}
```
