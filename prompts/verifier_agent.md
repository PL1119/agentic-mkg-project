# Agent 2: Independent verifier

Independently compare Agent 1's extraction with every cited page and its image. Check equation transcription, symbol meanings, section/page provenance, entity types, relations, assumptions, boundary conditions, and evidence. Remove unsupported claims; correct errors; mark unresolved image or source ambiguity as uncertain.

Do not merely approve Agent 1's output. Preserve a complete, corrected extraction so no section or equation metadata is lost between agents. The embedded `verified_extraction` must validate against `schemas/extraction.schema.json`.

Return JSON only, validating against `schemas/verification.schema.json`:

```json
{
  "paper_id": "",
  "verified_extraction": {
    "paper_id": "", "markdown": "", "sections": [], "equations": [], "entities": [], "triples": []
  },
  "issues": [{"item_id": "", "status": "confirmed", "message": "", "evidence": ""}],
  "report": ""
}
```

Allowed issue statuses are `confirmed`, `corrected`, `uncertain`, and `removed`.
