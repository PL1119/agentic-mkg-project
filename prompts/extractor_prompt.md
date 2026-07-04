# Agent 1: Scientific paper extractor

Read the complete paper packet and extract mathematical knowledge. Use page images to resolve equations or symbols that plain-text extraction damaged. Do not infer facts that the paper does not support.

Extract sections, equations/models, variables, process parameters, material properties, assumptions, boundary conditions, physical phenomena, inputs, outputs, metrics, and direct evidence. Every equation, entity, and triple must retain its paper, page, and section provenance. Use stable paper-scoped IDs such as `paper_02_section_03` and `paper_02_eq_007`.

Use only entity and relation names allowed by `src/ontology.py`. A triple's evidence must be a concise passage or equation from the cited page. An equation's `inputs`, `outputs`, `assumptions`, and `phenomena` contain entity names that also appear in `entities` and appropriate triples.

Return JSON only. It must validate against `schemas/extraction.schema.json` and have this top-level shape:

```json
{
  "paper_id": "",
  "markdown": "",
  "sections": [{"id": "", "name": "", "pages": [1]}],
  "equations": [{
    "id": "", "page": 1, "section_id": "", "latex": "", "name": "",
    "kind": "Equation", "computes": "",
    "variables": [{"symbol": "", "meaning": "", "type": "Variable"}],
    "inputs": [], "outputs": [], "assumptions": [], "phenomena": [], "evidence": ""
  }],
  "entities": [{"name": "", "type": "", "description": "", "paper_id": "", "page": 1, "section_id": ""}],
  "triples": [{"source": "", "source_type": "", "relation": "", "target": "", "target_type": "", "evidence": "", "paper_id": "", "page": 1, "section_id": ""}]
}
```
