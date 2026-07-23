"""Evidence and provenance helpers for governed answers."""

from __future__ import annotations

from typing import Any


def build_evidence_rows(answer: dict[str, Any]) -> list[dict[str, Any]]:
    rows = []
    verification = (answer.get("verification_summary") or {}).get("overall_status", "")
    governance = (answer.get("governance_summary") or {}).get("lifecycle_status", "")
    for item in answer.get("evidence", []):
        rows.append(
            {
                "paper": item.get("paper_id") or answer.get("provenance", {}).get("paper_id", ""),
                "page": item.get("page") or answer.get("provenance", {}).get("page", ""),
                "section": item.get("section") or answer.get("provenance", {}).get("section", ""),
                "chunk": item.get("chunk_id") or answer.get("provenance", {}).get("chunk_id", ""),
                "evidence_text": item.get("evidence_text") or item.get("text") or item.get("label") or "",
                "evidence_id": item.get("evidence_id") or item.get("node_id") or "",
                "graph_node_ids": answer.get("support_bundle_ids", []),
                "verification_status": verification,
                "governance_status": governance,
            }
        )
    return rows
