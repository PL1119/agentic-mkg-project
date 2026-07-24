"""Human-review packet generation for Phase 3B5."""

from __future__ import annotations

from .models import HumanDecision, ReviewPacket, SupportLabel
from .source_loader import stable_id


def build_review_packet(packet: dict, repaired: dict, readiness: dict) -> ReviewPacket:
    record = repaired["repaired_record"]
    review_packet_id = stable_id("repair_review", [packet["candidate_record_id"], repaired["repaired_record_id"]])
    support_rows = []
    for collection_name in ("direct_support_annotations", "paraphrased_support_annotations", "inferred_support_annotations"):
        for item in repaired[collection_name]:
            support_rows.append(item)
    support_rows.sort(key=lambda item: (item["field_path"], item["label"]))
    evidence_rows = []
    for item in packet["source_evidence"]:
        evidence_rows.append(item)
    for item in packet["source_invalidity_statements"]:
        evidence_rows.append(item)
    for item in packet["source_implementation_statements"]:
        evidence_rows.append(item)
    markdown_lines = [
        f"# Evidence Repair Review: {packet['candidate_name']}",
        "",
        "## 1. Candidate identity",
        f"- Candidate record ID: `{packet['candidate_record_id']}`",
        f"- Source proposal ID: `{packet['source_proposal_id']}`",
        f"- Source verification result ID: `{packet['source_verification_result_id']}`",
        f"- Source controller decision ID: `{packet['source_controller_decision_id']}`",
        f"- Review-only promotion packet: `{packet['source_review_packet']}`",
        "",
        "## 2. Equation/model",
        record.get("original_equation") or "Not recorded.",
        "",
        "## 3. Scientific purpose",
        record.get("purpose") or "UNKNOWN",
        "",
        "## 4. Why it matters",
        record.get("physical_meaning") or "UNKNOWN",
        "",
        "## 5. Required inputs",
    ]
    for item in record.get("inputs", []) + record.get("variables", []) + record.get("parameters", []):
        markdown_lines.append(f"- {item.get('symbol') or item.get('name')}: {item.get('description') or 'UNKNOWN'}")
    markdown_lines.extend(["", "## 6. Produced outputs"])
    for item in record.get("outputs", []):
        markdown_lines.append(f"- {item.get('symbol') or item.get('name')}: {item.get('description') or 'UNKNOWN'}")
    markdown_lines.extend(["", "## 7. Variables and parameters"])
    for item in record.get("variables", []) + record.get("parameters", []):
        unit = item.get("unit", {}).get("unit_text") if isinstance(item.get("unit"), dict) else None
        markdown_lines.append(f"- {item.get('symbol') or item.get('name')}: {item.get('description') or 'UNKNOWN'}; unit={unit or 'UNKNOWN'}")
    markdown_lines.extend(["", "## 8. Units"])
    markdown_lines.append(f"- Units readiness: `{readiness['units']}`")
    markdown_lines.extend(["", "## 9. How to apply it"])
    for step in record.get("implementation_procedure", []):
        markdown_lines.append(f"- Step {step.get('order')}: {step.get('instruction')}")
    markdown_lines.extend(["", "## 10. Assumptions"])
    for item in record.get("assumptions", []):
        markdown_lines.append(f"- {item.get('description')}")
    markdown_lines.extend(["", "## 11. Initial and boundary conditions"])
    markdown_lines.append(f"- Initial conditions: `{readiness['initial_conditions']}`")
    markdown_lines.append(f"- Boundary conditions: `{readiness['boundary_conditions']}`")
    markdown_lines.extend(["", "## 12. Applicable materials and regimes"])
    for item in record.get("applicable_materials", []):
        markdown_lines.append(f"- Material context: {item}")
    for item in record.get("applicable_regimes", []):
        markdown_lines.append(f"- Regime context: {item}")
    markdown_lines.extend(["", "## 13. Validity conditions"])
    markdown_lines.append(f"- Validity-range status: `{readiness['validity_ranges']}`")
    for item in record.get("validity_conditions", []):
        markdown_lines.append(f"- {item.get('description')}")
    markdown_lines.extend(["", "## 14. Invalidity and failure conditions"])
    if record.get("invalidity_conditions"):
        for item in record["invalidity_conditions"]:
            markdown_lines.append(f"- {item.get('description')}")
    else:
        markdown_lines.append("- UNKNOWN")
    markdown_lines.extend(["", "## 15. Numerical and implementation considerations"])
    for item in record.get("numerical_considerations", []):
        markdown_lines.append(f"- {item}")
    markdown_lines.extend(["", "## 16. Evidence table with paper/page/section/chunk/evidence IDs"])
    for item in evidence_rows:
        markdown_lines.append(
            f"- `{item['paper_id']}` p.{item.get('page')} sec `{item.get('section_id')}` chunk `{item.get('chunk_id')}` ev `{item.get('evidence_id')}`: {item.get('text') or ''}"
        )
    markdown_lines.extend(["", "## 17. Direct versus inferred field table"])
    for item in support_rows:
        extra = item.get("rationale") or item.get("bounded_excerpt") or ""
        markdown_lines.append(f"- `{item['field_path']}` -> `{item['label']}`: {extra}")
    markdown_lines.extend(["", "## 18. Remaining blocking gaps"])
    for item in repaired["blocking_gaps_remaining"]:
        markdown_lines.append(f"- {item}")
    markdown_lines.extend(["", "## 19. Reviewer checklist"])
    markdown_lines.extend(
        [
            "- Confirm all DIRECT and PARAPHRASED fields are backed by the cited source text.",
            "- Confirm INFERRED fields are acceptable for human review but not treated as authoritative.",
            "- Confirm no units, ranges, or applicability claims were invented.",
            "- Confirm the repaired record should remain non-authoritative until explicit human approval.",
        ]
    )
    markdown_lines.extend(["", "## 20. Available human decisions"])
    for decision in HumanDecision:
        markdown_lines.append(f"- `{decision.value}`")
    packet_document = {
        "review_packet_id": review_packet_id,
        "candidate_record_id": packet["candidate_record_id"],
        "candidate_name": packet["candidate_name"],
        "allowed_human_decisions": [item.value for item in HumanDecision],
        "repair_status": repaired["repair_status"],
        "readiness_outcome": readiness["readiness_outcome"],
        "support_table": support_rows,
        "evidence_table": evidence_rows,
        "blocking_gaps": repaired["blocking_gaps_remaining"],
        "human_review_required": True,
        "authoritative": False,
    }
    return ReviewPacket(
        review_packet_id=review_packet_id,
        candidate_record_id=packet["candidate_record_id"],
        candidate_name=packet["candidate_name"],
        packet=packet_document,
        markdown="\n".join(markdown_lines),
    )
