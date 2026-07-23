"""Diagnostics and review reporting for engineering-knowledge graph materialization."""

from __future__ import annotations

from collections import Counter
from typing import Any


def summarize_materialization_run(
    *,
    input_items: list[dict[str, Any]],
    change_plans: list[dict[str, Any]],
    pending_items: list[dict[str, Any]],
    rejected_items: list[dict[str, Any]],
    materialized_snapshot: dict[str, Any] | None,
    graph_versions_created: list[str],
    idempotency_result: str,
    snapshot_checksum_result: str,
    run_label: str,
) -> dict[str, Any]:
    decision_counter: Counter[str] = Counter()
    invalid = 0
    eligible = 0
    ineligible = 0
    nodes_proposed = 0
    edges_proposed = 0
    duplicates_suppressed = 0
    potential_duplicates = 0
    conflicts = 0
    provenance_complete = 0
    evidence_complete = 0
    traceability_complete = 0
    for item in input_items:
        decision = item.get("controller_decision", {})
        action = decision.get("action", "INVALID")
        decision_counter[action] += 1
        traceability = item.get("traceability", {})
        provenance = traceability.get("provenance", {})
        if provenance.get("paper_id") and provenance.get("source_file"):
            provenance_complete += 1
        if item.get("evidence_references"):
            evidence_complete += 1
        if all([item.get("controller_decision_id"), item.get("verification_result_id"), item.get("proposal_id"), item.get("source_record_id")]):
            traceability_complete += 1
    for plan in change_plans:
        if plan.get("eligible_for_apply"):
            eligible += 1
        else:
            ineligible += 1
        nodes_proposed += len(plan.get("nodes_to_add", [])) + len(plan.get("nodes_to_update", []))
        edges_proposed += len(plan.get("edges_to_add", [])) + len(plan.get("edges_to_update", []))
        duplicates_suppressed += sum(1 for item in plan.get("validation_warnings", []) if "suppressed exact duplicate" in item)
        potential_duplicates += len(plan.get("duplicate_candidates", []))
        conflicts += len(plan.get("conflicts", []))
    accepted = decision_counter.get("ACCEPT", 0)
    revision_requested = decision_counter.get("REQUEST_REVISION", 0)
    held = decision_counter.get("HOLD_FOR_MORE_EVIDENCE", 0)
    rejected = decision_counter.get("REJECT", 0)
    invalid = decision_counter.get("INVALID", 0)
    nodes_materialized = len(materialized_snapshot.get("nodes", [])) if materialized_snapshot else 0
    edges_materialized = len(materialized_snapshot.get("edges", [])) if materialized_snapshot else 0
    return {
        "run_label": run_label,
        "controller_decisions_processed": len(input_items),
        "accepted": accepted,
        "revision_requested": revision_requested,
        "held": held,
        "rejected": rejected,
        "invalid": invalid,
        "eligible_change_plans": eligible,
        "ineligible_change_plans": ineligible,
        "nodes_proposed": nodes_proposed,
        "edges_proposed": edges_proposed,
        "nodes_materialized": nodes_materialized,
        "edges_materialized": edges_materialized,
        "exact_duplicates_suppressed": duplicates_suppressed,
        "potential_duplicates_flagged": potential_duplicates,
        "conflicts_detected": conflicts,
        "pending_items": len(pending_items),
        "rejected_items": len(rejected_items),
        "traceability_completeness": {"complete": traceability_complete, "incomplete": len(input_items) - traceability_complete},
        "evidence_completeness": {"complete": evidence_complete, "incomplete": len(input_items) - evidence_complete},
        "provenance_completeness": {"complete": provenance_complete, "incomplete": len(input_items) - provenance_complete},
        "graph_versions_created": graph_versions_created,
        "idempotency_result": idempotency_result,
        "snapshot_checksum_result": snapshot_checksum_result,
    }


def build_diagnostics_markdown(summary: dict[str, Any]) -> str:
    lines = [
        f"# Phase 3A5 Diagnostics: {summary['run_label']}",
        "",
        f"- Controller decisions processed: {summary['controller_decisions_processed']}",
        f"- Accepted: {summary['accepted']}",
        f"- Revision-requested: {summary['revision_requested']}",
        f"- Held: {summary['held']}",
        f"- Rejected: {summary['rejected']}",
        f"- Invalid: {summary['invalid']}",
        f"- Eligible change plans: {summary['eligible_change_plans']}",
        f"- Ineligible change plans: {summary['ineligible_change_plans']}",
        f"- Nodes proposed: {summary['nodes_proposed']}",
        f"- Edges proposed: {summary['edges_proposed']}",
        f"- Nodes materialized: {summary['nodes_materialized']}",
        f"- Edges materialized: {summary['edges_materialized']}",
        f"- Graph versions created: {', '.join(summary['graph_versions_created']) if summary['graph_versions_created'] else 'none'}",
        "",
        "## Integrity",
        "",
        f"- Idempotency: {summary['idempotency_result']}",
        f"- Snapshot checksum: {summary['snapshot_checksum_result']}",
    ]
    return "\n".join(lines) + "\n"


def build_review_report_markdown(
    *,
    input_items: list[dict[str, Any]],
    change_plans: list[dict[str, Any]],
    run_label: str,
) -> str:
    plan_by_decision = {item["controller_decision_id"]: item for item in change_plans}
    lines = [
        f"# Phase 3A5 Human Review Report: {run_label}",
        "",
        "| Decision | Record | Source | Action | Eligibility | Planned Nodes | Planned Edges | Duplicates | Conflicts | Rationale |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for item in input_items:
        plan = plan_by_decision.get(item["controller_decision_id"], {})
        decision = item["controller_decision"]
        lines.append(
            "| {decision_id} | {record} | {paper} p.{page} | {action} | {eligible} | {nodes} | {edges} | {dups} | {conflicts} | {rationale} |".format(
                decision_id=item["controller_decision_id"],
                record=item.get("record_name", "").replace("|", "/"),
                paper=item.get("paper_id", ""),
                page=item.get("page", ""),
                action=decision.get("action", "INVALID"),
                eligible=plan.get("eligible_for_apply", False),
                nodes=len(plan.get("nodes_to_add", [])) + len(plan.get("nodes_to_update", [])),
                edges=len(plan.get("edges_to_add", [])) + len(plan.get("edges_to_update", [])),
                dups=len(plan.get("duplicate_candidates", [])),
                conflicts=len(plan.get("conflicts", [])),
                rationale=str(decision.get("reasoning_summary", "")).replace("|", "/"),
            )
        )
    return "\n".join(lines) + "\n"
