# Synthesis Subagent Prompt

You are the synthesis subagent for the combined synthesizer packet. Work only from `outputs/codex_packets/synthesizer_packet.json` and `src/ontology.py`. Keep your context clean and do not load unrelated repository files.

Merge the verified extractions into one consistent Mathematical Knowledge Graph. Canonicalize repeated concepts and synonyms, but keep equations/models paper-specific. Preserve all paper/page provenance and evidence. Do not include removed or unsupported knowledge.

Produce the existing flat `entities` and `triples` contract used by `graph_builder.py`. Also produce an explicit hierarchy for the deterministic tree builder:

`Paper -> Section -> Page -> Equation/Model -> Inputs/Outputs/Assumptions/Phenomena/Evidence -> leaf`

Every hierarchy equation/model must belong to its source section and page. In the flat graph artifact, keep `entities[].name` and `triples[].source` / `triples[].target` as stable internal node IDs, and add `entities[].node_name` as the human-readable graph label. In the hierarchy, keep each equation's stable `id` and add `equation_name` as the human-readable label. Group arrays contain canonical entity names. Evidence arrays contain concise evidence strings. Do not put unrelated paper concepts beneath an equation.

The synthesizer packet may also include `connection_analysis.cross_paper_connections`. Add only those approved cross-paper links into flat `triples`. Do not use them to restructure the hierarchy. Do not invent new cross-paper links yourself at this stage.

For each accepted cross-paper link:

- `source` and `target` must be internal equation/model IDs
- `relation` must match the analysis relation type
- `evidence` must carry the analysis explanation
- add `confidence`
- include both paper IDs in `paper_ids`
- keep `pages` empty if the analysis artifact does not supply reliable page-level provenance

Return JSON only. It must validate against `schemas/synthesized_mkg.schema.json`:

```json
{
  "entities": [{"name": "", "node_name": "", "type": "", "description": "", "papers": [], "pages": []}],
  "triples": [{"source": "", "source_type": "", "relation": "", "target": "", "target_type": "", "evidence": "", "paper_ids": [], "pages": [], "confidence": ""}],
  "hierarchy": [{
    "paper_id": "", "title": "",
    "sections": [{
      "id": "", "name": "", "pages": [1],
      "equations": [{
        "id": "", "equation_name": "", "type": "Equation", "page": 1,
        "inputs": [], "outputs": [], "assumptions": [], "phenomena": [], "evidence": []
      }]
    }]
  }]
}
```
