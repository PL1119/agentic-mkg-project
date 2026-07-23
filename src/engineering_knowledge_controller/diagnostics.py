"""Diagnostics and reporting for the Phase 3A4 controller prototype."""

from __future__ import annotations

from collections import Counter
from typing import Any


def summarize_controller_run(packets, decisions) -> dict[str, Any]:
    action_counter: Counter[str] = Counter()
    rejection_reasons: Counter[str] = Counter()
    revision_reasons: Counter[str] = Counter()
    provenance_complete = 0
    traceability_complete = 0
    for packet, decision in zip(packets, decisions, strict=False):
        action_counter[decision["action"]] += 1
        traceability = packet.get("traceability", {})
        provenance = traceability.get("provenance", {})
        if provenance.get("paper_id") and provenance.get("source_file"):
            provenance_complete += 1
        if all(
            [
                packet.get("reviewed_proposal_id"),
                packet.get("original_builder_proposal_id"),
                packet.get("verification_result_id"),
                packet.get("subject_record_id"),
                traceability.get("paper_id"),
            ]
        ):
            traceability_complete += 1
        if decision["action"] == "REJECT":
            for reason in decision.get("blocking_issues", []):
                rejection_reasons[reason] += 1
        if decision["action"] == "REQUEST_REVISION":
            for reason in decision.get("requested_revisions", []):
                revision_reasons[reason] += 1
    return {
        "reviewed_proposals": len(packets),
        "accepted": action_counter.get("ACCEPT", 0),
        "requiring_revision": action_counter.get("REQUEST_REVISION", 0),
        "held": action_counter.get("HOLD_FOR_MORE_EVIDENCE", 0),
        "rejected": action_counter.get("REJECT", 0),
        "decision_distribution": dict(sorted(action_counter.items())),
        "common_rejection_reasons": dict(rejection_reasons.most_common()),
        "common_revision_reasons": dict(revision_reasons.most_common()),
        "provenance_completeness": {
            "complete": provenance_complete,
            "incomplete": len(packets) - provenance_complete,
        },
        "traceability_completeness": {
            "complete": traceability_complete,
            "incomplete": len(packets) - traceability_complete,
        },
    }


def build_controller_diagnostics_markdown(summary: dict[str, Any]) -> str:
    lines = [
        "# Phase 3A4 Controller Diagnostics",
        "",
        f"- Reviewed proposals: {summary['reviewed_proposals']}",
        f"- Accepted: {summary['accepted']}",
        f"- Requiring revision: {summary['requiring_revision']}",
        f"- Held: {summary['held']}",
        f"- Rejected: {summary['rejected']}",
        "",
        "## Decision Distribution",
        "",
    ]
    for label, count in summary["decision_distribution"].items():
        lines.append(f"- {label}: {count}")
    lines.extend(["", "## Common Rejection Reasons", ""])
    if summary["common_rejection_reasons"]:
        for label, count in summary["common_rejection_reasons"].items():
            lines.append(f"- {label}: {count}")
    else:
        lines.append("- none")
    lines.extend(["", "## Common Revision Reasons", ""])
    if summary["common_revision_reasons"]:
        for label, count in summary["common_revision_reasons"].items():
            lines.append(f"- {label}: {count}")
    else:
        lines.append("- none")
    return "\n".join(lines) + "\n"


def build_recommendation_report_markdown(packets, decisions) -> str:
    lines = [
        "# Phase 3A4 Controller Recommendation Report",
        "",
        "| Record | Source | Reviewed Proposal | Verifier Recommendation | Controller Action | Reasoning | Requested Revisions | Evidence | Traceability |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for packet, decision in zip(packets, decisions, strict=False):
        reviewed = packet["reviewed_proposal"]
        record = reviewed["original_proposal"]["proposed_payload"]["record"]
        traceability = packet["traceability"]
        source = f"{traceability.get('paper_id', '')} p.{traceability.get('page', '')}"
        reasoning = decision["reasoning_summary"].replace("|", "/")
        revisions = "; ".join(decision.get("requested_revisions", [])).replace("|", "/")
        evidence = "; ".join(decision.get("supporting_evidence", [])[:4])
        traceability_ok = "complete" if traceability.get("paper_id") and traceability.get("reviewed_proposal_id") and traceability.get("verification_result_id") else "incomplete"
        lines.append(
            "| {record} | {source} | {proposal} | {verifier} | {action} | {reasoning} | {revisions} | {evidence} | {traceability_ok} |".format(
                record=record.get("name", "").replace("|", "/"),
                source=source,
                proposal=packet["reviewed_proposal_id"],
                verifier=reviewed.get("verifier_recommendation", ""),
                action=decision["action"],
                reasoning=reasoning,
                revisions=revisions,
                evidence=evidence,
                traceability_ok=traceability_ok,
            )
        )
    return "\n".join(lines) + "\n"
