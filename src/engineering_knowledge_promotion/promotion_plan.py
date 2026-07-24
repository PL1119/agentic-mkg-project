"""Promotion-plan creation for explicit approvals."""

from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from typing import Any

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_graph.constants import GRAPH_OUTPUT_ROOT
from src.engineering_knowledge_graph.materializer import _load_current_snapshot, build_change_plan_for_input
from src.engineering_knowledge_graph.versioning import next_graph_version

from .audit_models import CorrectionType, GraphPromotionPlan, PromotionDecisionKind


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _apply_correction(document: dict[str, Any], correction: dict[str, Any]) -> None:
    path = correction["affected_field"].split(".")
    target = document
    for segment in path[:-1]:
        target = target[int(segment)] if segment.isdigit() else target[segment]
    last = int(path[-1]) if path[-1].isdigit() else path[-1]
    target[last] = correction["corrected_value"]


def build_graph_promotion_plan(
    bundle: dict[str, Any],
    decision: dict[str, Any],
    *,
    graph_output_root=GRAPH_OUTPUT_ROOT,
    corrections: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    if decision["decision"] not in {
        PromotionDecisionKind.APPROVE.value,
        PromotionDecisionKind.APPROVE_WITH_LIMITATIONS.value,
    }:
        raise ValueError("Only APPROVE and APPROVE_WITH_LIMITATIONS decisions may produce promotion plans.")

    corrected_item = deepcopy(bundle["materialization_input"])
    corrected_record = corrected_item["record"]
    applied_corrections: list[dict[str, Any]] = []
    for correction in corrections or []:
        if correction["correction_type"] not in {item.value for item in CorrectionType}:
            raise ValueError(f"Unsupported correction type {correction['correction_type']!r}")
        if correction.get("changes_scientific_meaning"):
            raise ValueError("Corrections that change scientific meaning are not supported.")
        _apply_correction(corrected_record, correction)
        applied_corrections.append(deepcopy(correction))

    corrected_record["limitations"] = list(dict.fromkeys(corrected_record.get("limitations", []) + decision.get("accepted_limitations", [])))
    corrected_record["promotion_required_warnings"] = list(dict.fromkeys(decision.get("required_warnings", [])))
    corrected_record["approved_with_limitations"] = bool(decision.get("approved_with_limitations"))
    corrected_record["promotion_decision_id"] = decision["promotion_decision_id"]
    corrected_record["promotion_reviewer"] = decision["reviewer"]
    corrected_record["promotion_reviewer_role"] = decision["reviewer_role"]
    corrected_item["controller_decision"]["action"] = "ACCEPT"
    corrected_item["controller_decision"]["reasoning_summary"] = decision["rationale"] or "Explicit reviewer approval."

    base_snapshot = _load_current_snapshot(graph_output_root)
    planned_version = next_graph_version(output_root=graph_output_root)
    change_plan = build_change_plan_for_input(
        corrected_item,
        base_snapshot=base_snapshot,
        base_graph_version=base_snapshot.graph_version,
        planned_graph_version=planned_version,
        created_at_override=decision.get("timestamp"),
    )
    plan = GraphPromotionPlan(
        promotion_plan_id=f"promotion_plan_{_stable_hash([bundle['proposal_id'], decision['promotion_decision_id']])[:12]}",
        base_graph_version=base_snapshot.graph_version,
        source_proposal_id=bundle["proposal_id"],
        source_controller_decision_id=bundle["controller_decision_id"],
        promotion_decision_id=decision["promotion_decision_id"],
        record_id=bundle["record_id"],
        record_corrections=applied_corrections,
        nodes_to_add=list(change_plan.nodes_to_add),
        edges_to_add=list(change_plan.edges_to_add),
        nodes_to_update_or_deprecate=list(change_plan.nodes_to_deprecate) + [item["node_id"] for item in change_plan.nodes_to_update],
        duplicate_candidates=list(change_plan.duplicate_candidates),
        conflicts=list(change_plan.conflicts),
        warnings=list(change_plan.validation_warnings),
        required_limitations=list(decision.get("accepted_limitations", [])),
        required_retrieval_warnings=list(decision.get("required_warnings", [])),
        required_answer_warnings=list(decision.get("required_warnings", [])),
        eligible_for_apply=change_plan.eligible_for_apply,
        deterministic_plan_signature=_stable_hash([bundle["proposal_id"], decision["promotion_decision_id"], model_to_dict(change_plan)]),
        materialization_change_plan=model_to_dict(change_plan),
    )
    return model_to_dict(plan)
