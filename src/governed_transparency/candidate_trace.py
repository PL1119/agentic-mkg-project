"""Workflow-trace construction for pending transparency candidates."""

from __future__ import annotations

from .candidate_models import WorkflowStageStatus


def build_workflow_trace(candidate: dict) -> list[WorkflowStageStatus]:
    trace: list[WorkflowStageStatus] = []
    bundle = candidate.get("bundle") or {}
    pending_item = candidate.get("pending_item") or {}
    repair_packet = candidate.get("repair_packet") or {}
    approval_packet = candidate.get("approval_packet") or {}
    implementation_verifier = candidate.get("implementation_verifier_reference") or {}

    trace.append(
        WorkflowStageStatus(
            stage="Builder",
            status="completed" if bundle.get("source_builder_packet_id") else "not_available",
            detail=bundle.get("proposal_id") or "No Builder proposal reference is available.",
            completed=bool(bundle.get("source_builder_packet_id")),
            source_artifact=bundle.get("builder_proposal_path"),
        )
    )
    trace.append(
        WorkflowStageStatus(
            stage="Engineering Knowledge Verifier",
            status=(bundle.get("verification_result", {}) or {}).get("overall_status", "not_available"),
            detail=(bundle.get("reviewed_proposal", {}) or {}).get("verifier_recommendation", "No verifier review is available."),
            completed=bool(bundle.get("verification_result_id")),
            source_artifact=bundle.get("verification_result_path"),
        )
    )
    trace.append(
        WorkflowStageStatus(
            stage="Controller",
            status=(bundle.get("controller_decision", {}) or {}).get("action", pending_item.get("decision_action", "not_available")),
            detail=(bundle.get("controller_decision", {}) or {}).get("reasoning_summary", pending_item.get("reason", "No controller decision is available.")),
            completed=bool(bundle.get("controller_decision_id") or pending_item.get("controller_decision_id")),
            source_artifact=bundle.get("controller_decision_path"),
        )
    )
    trace.append(
        WorkflowStageStatus(
            stage="Repair",
            status=(repair_packet.get("packet", {}) or {}).get("repair_status", "not_started"),
            detail=(repair_packet.get("packet", {}) or {}).get("readiness_outcome", "No repair artifact is available."),
            completed=bool(repair_packet),
            source_artifact=candidate.get("repair_packet_path"),
        )
    )
    trace.append(
        WorkflowStageStatus(
            stage="Implementer",
            status="not_candidate_specific",
            detail="No candidate-specific real governed implementer proposal is available while approved-model count remains zero.",
            completed=False,
            source_artifact=None,
        )
    )
    trace.append(
        WorkflowStageStatus(
            stage="Implementation Verifier",
            status=implementation_verifier.get("overall_status", "not_candidate_specific"),
            detail=implementation_verifier.get("implementation_readiness", "No candidate-specific implementation-verifier result is available."),
            completed=bool(implementation_verifier),
            source_artifact=candidate.get("implementation_verifier_path"),
        )
    )
    trace.append(
        WorkflowStageStatus(
            stage="Human Approval",
            status="packet_generated_pending_decision" if approval_packet else "not_started",
            detail="A human approval packet exists, but no authoritative approval decision has been completed." if approval_packet else "No human approval packet is available for this candidate.",
            completed=bool(approval_packet),
            source_artifact=candidate.get("approval_packet_path"),
        )
    )
    return trace
