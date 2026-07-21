# Builder Task

Read the packet below and produce a JSON object that follows the Builder output schema.

Required behavior:

- Capture what the equation or model is.
- Capture why it matters only when supported or clearly inferred from the packet.
- Capture how to apply it without inventing unsupported scientific detail.
- Capture when it is applicable only if the packet supports that claim.
- Keep direct evidence and inferred knowledge clearly separated.
- Preserve exact packet provenance.
- Leave unsupported fields absent or unknown.
- If information is too weak, explain that in `unsupported_notes` or `rejected_candidates`.
- Never perform canonical merging across papers or packets.
- Never mark the record authoritative or verified.

Packet JSON:

```json
{{PACKET_JSON}}
```
