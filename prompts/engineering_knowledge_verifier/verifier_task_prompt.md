# Verifier Task

Read the packet below and produce a JSON object that follows the Verifier output schema.

Required behavior:

- Review the Builder record independently.
- Preserve exact evidence and provenance.
- Evaluate each verification category separately.
- Treat direct claims and inferred claims differently.
- Strongly prefer `insufficient_information` over unsupported scientific invention.
- Recommend revisions and limitations without editing the record in place.
- Keep the output non-authoritative.

Packet JSON:

```json
{{PACKET_JSON}}
```
