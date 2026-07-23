"""Human-review packet generation for real promotion audit."""

from __future__ import annotations

import hashlib
import json
from typing import Any

from .audit_models import ReviewPacket


def _stable_id(proposal_id: str, record_id: str) -> str:
    digest = hashlib.sha256(json.dumps([proposal_id, record_id], separators=(",", ":")).encode("utf-8")).hexdigest()[:12]
    return f"promotion_review_{digest}"


def build_review_packet(bundle: dict[str, Any], readiness: dict[str, Any], gaps: list[dict[str, Any]]) -> ReviewPacket:
    record = bundle["record"]
    verification = bundle["verification_result"]
    controller = bundle["controller_decision"]
    packet = {
        "review_packet_id": _stable_id(bundle["proposal_id"], bundle["record_id"]),
        "proposal_id": bundle["proposal_id"],
        "record_id": bundle["record_id"],
        "record_identity": {
            "name": record.get("name"),
            "record_type": record.get("record_type"),
            "equation_text": record.get("original_equation"),
        },
        "source_provenance": record.get("provenance", {}),
        "equation_or_model": record.get("original_equation"),
        "what_it_represents": record.get("physical_meaning"),
        "why_it_matters": record.get("purpose"),
        "inputs_and_outputs": {
            "inputs": record.get("inputs", []),
            "outputs": record.get("outputs", []),
            "variables": record.get("variables", []),
            "parameters": record.get("parameters", []),
        },
        "assumptions": record.get("assumptions", []),
        "applicability": {
            "materials": record.get("applicable_materials", []),
            "regimes": record.get("applicable_regimes", []),
        },
        "validity_and_invalidity": {
            "validity_conditions": record.get("validity_conditions", []),
            "validity_ranges": record.get("validity_ranges", []),
            "invalidity_conditions": record.get("invalidity_conditions", []),
        },
        "implementation_guidance": record.get("implementation_procedure", []),
        "evidence_excerpts": record.get("evidence", []),
        "builder_annotations": bundle["reviewed_proposal"]["original_proposal"]["proposed_payload"].get("field_support_annotations", []),
        "verifier_findings_by_category": verification.get("category_results", []),
        "controller_decision": {
            "action": controller.get("action"),
            "reasoning_summary": controller.get("reasoning_summary"),
            "reasoning_details": controller.get("reasoning_details", []),
            "requested_revisions": controller.get("requested_revisions", []),
        },
        "blocking_gaps": readiness.get("blocking_gaps", []),
        "non_blocking_limitations": readiness.get("non_blocking_limitations", []),
        "promotion_readiness": readiness,
        "recommended_action": readiness.get("recommended_action"),
        "human_review_checklist": [
            "Confirm the equation/model identity is preserved exactly.",
            "Confirm no unsupported scientific enrichment has been added.",
            "Confirm limitations are acceptable for user-facing governed retrieval.",
            "Confirm evidence and provenance support every accepted claim.",
        ],
        "proposed_final_status": readiness.get("recommended_action"),
        "acceptance_consequences": {
            "graph_population": "If approved, this record can become eligible for governed retrieval and grounded engineering answers.",
            "limitations_must_propagate": True,
        },
    }
    markdown_lines = [
        f"# Review Packet: {record.get('name', bundle['record_id'])}",
        "",
        "## 1. Record identity",
        f"- Proposal ID: `{bundle['proposal_id']}`",
        f"- Record ID: `{bundle['record_id']}`",
        f"- Name: {record.get('name', '')}",
        "",
        "## 2. Source paper and provenance",
        f"- Paper: `{record.get('provenance', {}).get('paper_id', '')}`",
        f"- Page: `{record.get('provenance', {}).get('page', '')}`",
        f"- Section: `{record.get('provenance', {}).get('section_name', '')}`",
        f"- Chunk: `{record.get('provenance', {}).get('chunk_id', '')}`",
        "",
        "## 3. Equation/model",
        record.get("original_equation") or "None recorded.",
        "",
        "## 4. What it represents",
        record.get("physical_meaning") or "Not explicitly stated.",
        "",
        "## 5. Why it matters",
        record.get("purpose") or "Not explicitly stated.",
        "",
        "## 6. Inputs and outputs",
    ]
    for item in record.get("variables", []) + record.get("inputs", []) + record.get("outputs", []) + record.get("parameters", []):
        markdown_lines.append(f"- {item.get('name') or item.get('label') or item.get('symbol')}")
    markdown_lines.extend(
        [
            "",
            "## 7. Variable and parameter definitions",
        ]
    )
    for item in record.get("variables", []) + record.get("parameters", []):
        markdown_lines.append(f"- {item.get('symbol') or item.get('name')}: {item.get('description') or 'No description.'}")
    markdown_lines.extend(["", "## 8. Assumptions"])
    for item in record.get("assumptions", []):
        markdown_lines.append(f"- {item.get('description', '')}")
    markdown_lines.extend(["", "## 9. Applicability"])
    for item in record.get("applicable_materials", []):
        markdown_lines.append(f"- Material: {item}")
    for item in record.get("applicable_regimes", []):
        markdown_lines.append(f"- Regime: {item}")
    markdown_lines.extend(["", "## 10. Validity and invalidity"])
    for item in record.get("validity_ranges", []) + record.get("validity_conditions", []):
        markdown_lines.append(f"- Validity: {item.get('description') or item}")
    for item in record.get("invalidity_conditions", []):
        markdown_lines.append(f"- Invalidity: {item.get('description') or item}")
    markdown_lines.extend(["", "## 11. Implementation guidance"])
    for step in record.get("implementation_procedure", []):
        markdown_lines.append(f"- Step {step.get('order')}: {step.get('instruction')}")
    markdown_lines.extend(["", "## 12. Evidence excerpts"])
    for evidence in record.get("evidence", [])[:6]:
        markdown_lines.append(f"- {evidence.get('paper_id', '')} p.{evidence.get('page', '')}: {evidence.get('evidence_text', '')}")
    markdown_lines.extend(["", "## 13. Builder annotations"])
    for annotation in packet["builder_annotations"]:
        markdown_lines.append(f"- {annotation.get('field_path')}: {annotation.get('label')}")
    markdown_lines.extend(["", "## 14. Verifier findings by category"])
    for category in verification.get("category_results", []):
        markdown_lines.append(f"- {category.get('category')}: {category.get('status')} - {category.get('summary')}")
    markdown_lines.extend(
        [
            "",
            "## 15. Controller decision and rationale",
            f"- Action: {controller.get('action')}",
            f"- Summary: {controller.get('reasoning_summary')}",
        ]
    )
    for item in controller.get("reasoning_details", []):
        markdown_lines.append(f"- {item}")
    markdown_lines.extend(["", "## 16. Blocking gaps"])
    for gap in readiness.get("blocking_gaps", []):
        markdown_lines.append(f"- {gap.get('category')}: {gap.get('detail')}")
    markdown_lines.extend(["", "## 17. Non-blocking limitations"])
    for gap in readiness.get("non_blocking_limitations", []):
        markdown_lines.append(f"- {gap.get('category')}: {gap.get('detail')}")
    markdown_lines.extend(
        [
            "",
            "## 18. Promotion readiness",
            f"- Readiness class: {readiness.get('readiness_class')}",
            f"- Readiness score: {readiness.get('readiness_score')}",
            f"- Recommended action: {readiness.get('recommended_action')}",
            "",
            "## 19. Human-review checklist",
        ]
    )
    for item in packet["human_review_checklist"]:
        markdown_lines.append(f"- {item}")
    markdown_lines.extend(
        [
            "",
            "## 20. Exact consequences of acceptance",
            "- The record becomes eligible for governed retrieval only if explicitly approved.",
            "- Any approved limitations and warnings must propagate to retrieval, answer generation, and Streamlit display.",
        ]
    )
    return ReviewPacket(
        proposal_id=bundle["proposal_id"],
        record_id=bundle["record_id"],
        review_packet_id=packet["review_packet_id"],
        packet=packet,
        markdown="\n".join(markdown_lines),
    )
