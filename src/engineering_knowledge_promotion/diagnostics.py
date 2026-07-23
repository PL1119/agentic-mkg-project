"""Diagnostics and pilot recommendation summaries for Phase 3B4."""

from __future__ import annotations

from collections import Counter
from typing import Any


def summarize_promotion_run(
    *,
    bundles: list[dict[str, Any]],
    audits: list[dict[str, Any]],
    readinesses: list[dict[str, Any]],
    explicit_decisions_loaded: int,
    promotion_plans: list[dict[str, Any]],
    graph_version_created: str | None,
) -> dict[str, Any]:
    hold_reasons = Counter()
    blocking_gaps = Counter()
    readiness_classes = Counter()
    recommended_actions = Counter()
    for audit, readiness in zip(audits, readinesses):
        for reason in audit.get("hold_reasons", []):
            hold_reasons[reason["category"]] += 1
            if reason.get("blocking"):
                blocking_gaps[reason["category"]] += 1
        readiness_classes[readiness["readiness_class"]] += 1
        recommended_actions[readiness["recommended_action"]] += 1

    sorted_candidates = sorted(
        zip(bundles, readinesses),
        key=lambda item: (
            item[1]["recommended_action"] not in {"APPROVE", "APPROVE_WITH_LIMITATIONS"},
            -item[1]["readiness_score"],
        ),
    )
    pilot_candidates = []
    for bundle, readiness in sorted_candidates[:3]:
        pilot_candidates.append(
            {
                "record_id": bundle["record_id"],
                "record_name": bundle["record"].get("name", bundle["record_id"]),
                "recommended_action": readiness["recommended_action"],
                "why_selected": "Closest current real proposal to a user-facing governed query while preserving explicit limitations.",
            }
        )

    return {
        "proposals_audited": len(bundles),
        "hold_reason_distribution": dict(hold_reasons),
        "blocking_gap_distribution": dict(blocking_gaps),
        "readiness_class_distribution": dict(readiness_classes),
        "recommended_action_distribution": dict(recommended_actions),
        "review_packets_generated": len(audits),
        "explicit_decisions_loaded": explicit_decisions_loaded,
        "approved_records": sum(1 for plan in promotion_plans if plan.get("eligible_for_apply")),
        "approved_with_limitations_records": sum(1 for plan in promotion_plans if plan.get("required_limitations")),
        "graph_plans_created": len(promotion_plans),
        "graph_plans_applied": sum(1 for plan in promotion_plans if plan.get("eligible_for_apply")),
        "graph_version_created": graph_version_created,
        "pilot_candidates": pilot_candidates,
        "provenance_completeness": {
            "complete": sum(
                1
                for audit in audits
                if all(audit["provenance_completeness"].values())
            ),
            "incomplete": sum(
                1
                for audit in audits
                if not all(audit["provenance_completeness"].values())
            ),
        },
        "traceability_completeness": {
            "complete": sum(1 for bundle in bundles if bundle.get("controller_decision_id") and bundle.get("verification_result_id")),
            "incomplete": sum(1 for bundle in bundles if not (bundle.get("controller_decision_id") and bundle.get("verification_result_id"))),
        },
    }


def build_diagnostics_markdown(summary: dict[str, Any]) -> str:
    lines = [
        "# Engineering Knowledge Promotion Diagnostics",
        "",
        f"- Proposals audited: {summary['proposals_audited']}",
        f"- Review packets generated: {summary['review_packets_generated']}",
        f"- Explicit decisions loaded: {summary['explicit_decisions_loaded']}",
        f"- Graph plans created: {summary['graph_plans_created']}",
        f"- Graph plans applied: {summary['graph_plans_applied']}",
        f"- Graph version created: {summary['graph_version_created'] or 'none'}",
        f"- Hold reasons: {summary['hold_reason_distribution']}",
        f"- Blocking gaps: {summary['blocking_gap_distribution']}",
        f"- Readiness classes: {summary['readiness_class_distribution']}",
        f"- Recommended actions: {summary['recommended_action_distribution']}",
    ]
    return "\n".join(lines)
