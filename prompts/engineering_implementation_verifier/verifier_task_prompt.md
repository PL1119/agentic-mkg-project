# Engineering Implementation Verifier Task Prompt

Return only valid JSON matching the verification-result schema.

Rules:

- Review the supplied proposal independently.
- Use only packet evidence and provenance.
- Preserve exact identifiers and traceability.
- Report blocking issues, warnings, missing information, and requested revisions explicitly.

Packet:

```json
{{VERIFICATION_PACKET_JSON}}
```
