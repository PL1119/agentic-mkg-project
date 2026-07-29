"""Adapters from Phase 3C3 human approvals into Phase 3B4 promotion plans."""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_graph.change_plan import GraphChangePlan
from src.engineering_knowledge_graph.materializer import _apply_change_plan, _load_current_snapshot, _persist_snapshot
from src.engineering_knowledge_graph.serialization import load_current_engineering_graph
from src.engineering_knowledge_promotion.decision_models import build_promotion_decision
from src.engineering_knowledge_promotion.promotion_plan import build_graph_promotion_plan


def adapt_human_decision_to_promotion(packet: dict[str, Any], decision: dict[str, Any], *, bundle: dict[str, Any]) -> tuple[dict[str, Any] | None, dict[str, Any]]:
    enriched_bundle = deepcopy(bundle)
    record = enriched_bundle["materialization_input"]["record"]
    record.update(
        {
            "approval_packet_id": packet["approval_packet_id"],
            "approval_decision_id": decision["decision_id"],
            "approval_decision": decision["decision"],
            "approval_reviewer_name": decision["reviewer_name"],
            "approval_reviewer_role": decision["reviewer_role"],
            "approval_decision_timestamp": decision["decision_timestamp"],
            "approval_explicit_confirmation": decision["explicit_confirmation"],
            "approved_applicability": decision.get("approved_applicability", {}),
        }
    )
    enriched_bundle["record"] = deepcopy(record)
    enriched_bundle["materialization_input"]["materialization_authority"] = "HUMAN_APPROVAL"
    enriched_bundle["materialization_input"]["human_approval_decision"] = deepcopy(decision)
    if decision["decision"] not in {"APPROVE", "APPROVE_WITH_LIMITATIONS"}:
        return None, enriched_bundle

    promotion_decision = build_promotion_decision(
        proposal_id=enriched_bundle["proposal_id"],
        record_id=enriched_bundle["record_id"],
        reviewer=decision["reviewer_name"],
        reviewer_role=decision["reviewer_role"],
        decision=decision["decision"],
        rationale=decision["rationale"],
        source_controller_decision_id=enriched_bundle["controller_decision_id"],
        approved_with_limitations=decision["decision"] == "APPROVE_WITH_LIMITATIONS",
        accepted_limitations=list(decision.get("approved_limitations", [])),
        required_warnings=list(dict.fromkeys(list(packet.get("required_warning_candidates", [])) + list(decision.get("required_warnings", [])))),
        required_record_corrections=[],
        supporting_verification_ids=[enriched_bundle["verification_result_id"]],
        supporting_evidence_ids=[item.get("evidence_id") for item in packet.get("evidence_references", []) if item.get("evidence_id")],
    )
    promotion_document = model_to_dict(promotion_decision)
    promotion_document["approval_packet_id"] = packet["approval_packet_id"]
    promotion_document["approval_decision_id"] = decision["decision_id"]
    promotion_document["approved_applicability"] = dict(decision.get("approved_applicability", {}))
    return promotion_document, enriched_bundle


def build_promotion_plan_from_human_approval(
    packet: dict[str, Any],
    decision: dict[str, Any],
    *,
    bundle: dict[str, Any],
    graph_output_root: Path,
) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    promotion_document, enriched_bundle = adapt_human_decision_to_promotion(packet, decision, bundle=bundle)
    if promotion_document is None:
        return None, None
    plan = build_graph_promotion_plan(enriched_bundle, promotion_document, graph_output_root=graph_output_root)
    return promotion_document, plan


def apply_promotion_plan(plan: dict[str, Any], *, graph_output_root: Path) -> str | None:
    if not plan.get("eligible_for_apply"):
        return None
    base_snapshot = _load_current_snapshot(graph_output_root)
    working = deepcopy(base_snapshot)
    current_view = load_current_engineering_graph(output_root=graph_output_root)
    pending_items = [
        item
        for item in current_view.list_pending_items()
        if item.get("source_record_id") != plan["record_id"]
    ]
    rejected_items = current_view.list_rejected_items()
    wrapped_plan = GraphChangePlan(**plan["materialization_change_plan"])
    graph_version = wrapped_plan.nodes_to_add[0].get("introduced_in_version") if wrapped_plan.nodes_to_add else None
    working = _apply_change_plan(working, wrapped_plan, graph_version=graph_version or "")
    versions_created, _checksum_status = _persist_snapshot(graph_output_root, working, pending_items, rejected_items)
    return versions_created[0] if versions_created else None
