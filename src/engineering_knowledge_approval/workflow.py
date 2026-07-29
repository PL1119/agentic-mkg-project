"""Offline Phase 3C3 approval workflow."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from src.engineering_graph_retrieval.constants import DATA_MODE_REAL, DATA_MODE_SYNTHETIC, DEFAULT_RETRIEVAL_MODE
from src.engineering_knowledge import model_to_dict
from src.grounded_engineering_answer.constants import OUTCOME_SYNTHETIC_EVALUATION_ONLY, SYNTHETIC_EXECUTION_MODE as ANSWER_SYNTHETIC_EXECUTION_MODE
from src.engineering_implementer.constants import SYNTHETIC_EXECUTION_MODE as IMPLEMENTER_SYNTHETIC_EXECUTION_MODE
from src.engineering_implementation_verifier.input_packets import _graph_references, _governed_equation_record
from src.engineering_implementation_verifier.constants import SYNTHETIC_EXECUTION_MODE as VERIFIER_SYNTHETIC_EXECUTION_MODE

from .adapter import apply_promotion_plan, build_promotion_plan_from_human_approval
from .constants import (
    APPROVAL_RESULT_SCHEMA_VERSION,
    GRAPH_OUTPUT_ROOT,
    OUTPUT_ROOT,
    REAL_MODE,
    REAL_PILOT_SLUG,
    REQUIRED_CONFIRMATION_TEXT,
    SYNTHETIC_MODE,
    SYNTHETIC_PILOT_SLUG,
)
from .diagnostics import build_diagnostics_markdown, compare_snapshots, snapshot_protected_paths
from .packet_builder import (
    build_human_approval_packet,
    build_synthetic_candidate_context,
    load_real_candidate_context,
    render_packet_markdown,
)
from .serialization import write_json_document, write_markdown
from .validation import validate_approval_result, validate_human_approval_decision, validate_human_approval_packet


def _dirs(root: Path) -> dict[str, Path]:
    mapping = {
        "real_packets": root / "real_review" / "packets",
        "real_templates": root / "real_review" / "decision_templates",
        "real_checklists": root / "real_review" / "reviewer_checklists",
        "real_blockers": root / "real_review" / "blockers",
        "real_options": root / "real_review" / "approve_with_limitations_options",
        "synthetic_fixtures": root / "synthetic_evaluation" / "fixtures",
        "synthetic_packets": root / "synthetic_evaluation" / "packets",
        "synthetic_decisions": root / "synthetic_evaluation" / "decisions",
        "synthetic_promotions": root / "synthetic_evaluation" / "promotion",
        "synthetic_graph": root / "synthetic_evaluation" / "graph",
        "synthetic_downstream": root / "synthetic_evaluation" / "downstream",
        "diagnostics": root / "diagnostics",
    }
    for path in mapping.values():
        path.mkdir(parents=True, exist_ok=True)
    return mapping


def generate_real_review_artifacts(output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or OUTPUT_ROOT
    dirs = _dirs(root)
    real_context = load_real_candidate_context()
    real_packet = build_human_approval_packet(real_context, data_mode=REAL_MODE)
    real_packet_errors = validate_human_approval_packet(real_packet)
    if real_packet_errors:
        raise ValueError("Invalid real human approval packet:\n- " + "\n- ".join(real_packet_errors))
    real_template = build_blank_human_decision_template(real_packet)
    blank_template_errors = validate_human_approval_decision(real_template, packet=real_packet, mode=REAL_MODE)
    write_json_document(real_packet, dirs["real_packets"] / f"{REAL_PILOT_SLUG}_approval_packet.json")
    write_markdown(render_packet_markdown(real_packet), dirs["real_packets"] / f"{REAL_PILOT_SLUG}_approval_packet.md")
    write_json_document(real_template, dirs["real_templates"] / f"{REAL_PILOT_SLUG}_blank_decision.json")
    write_markdown(_reviewer_checklist(real_packet), dirs["real_checklists"] / f"{REAL_PILOT_SLUG}_checklist.md")
    write_json_document(real_packet["blocking_issues"], dirs["real_blockers"] / f"{REAL_PILOT_SLUG}_blocking_issues.json")
    write_json_document(
        real_packet["scientifically_defensible_approve_with_limitations_options"],
        dirs["real_options"] / f"{REAL_PILOT_SLUG}_approve_with_limitations_options.json",
    )
    return {
        "packet": real_packet,
        "blank_template": real_template,
        "blank_template_errors": blank_template_errors,
        "packet_path": dirs["real_packets"] / f"{REAL_PILOT_SLUG}_approval_packet.json",
        "template_path": dirs["real_templates"] / f"{REAL_PILOT_SLUG}_blank_decision.json",
    }


def apply_real_human_decision(decision_path: Path, *, output_root: Path | None = None, graph_output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or OUTPUT_ROOT
    graph_root = graph_output_root or GRAPH_OUTPUT_ROOT
    generation = generate_real_review_artifacts(output_root=root)
    packet = generation["packet"]
    decision = json.loads(Path(decision_path).read_text(encoding="utf-8"))
    errors = validate_human_approval_decision(decision, packet=packet, mode=REAL_MODE)
    if errors:
        raise ValueError("Invalid real human approval decision:\n- " + "\n- ".join(errors))
    context = load_real_candidate_context()
    promotion_decision, promotion_plan = build_promotion_plan_from_human_approval(
        packet,
        decision,
        bundle=context["bundle"],
        graph_output_root=graph_root,
    )
    if promotion_plan is None or not promotion_plan.get("eligible_for_apply"):
        raise ValueError("Decision did not produce an eligible promotion plan.")
    graph_version = apply_promotion_plan(promotion_plan, graph_output_root=graph_root)
    decisions_dir = root / "real_review" / "decisions"
    promotion_dir = root / "real_review" / "promotion"
    decisions_dir.mkdir(parents=True, exist_ok=True)
    promotion_dir.mkdir(parents=True, exist_ok=True)
    write_json_document(decision, decisions_dir / f"{REAL_PILOT_SLUG}_decision.json")
    write_json_document(promotion_decision, promotion_dir / f"{REAL_PILOT_SLUG}_promotion_decision.json")
    write_json_document(promotion_plan, promotion_dir / f"{REAL_PILOT_SLUG}_promotion_plan.json")
    return {
        "graph_version": graph_version,
        "decision_path": decisions_dir / f"{REAL_PILOT_SLUG}_decision.json",
        "promotion_plan_path": promotion_dir / f"{REAL_PILOT_SLUG}_promotion_plan.json",
    }


def build_blank_human_decision_template(packet: dict[str, Any]) -> dict[str, Any]:
    return {
        "decision_id": "REQUIRED_DECISION_ID",
        "approval_packet_id": packet["approval_packet_id"],
        "candidate_record_id": packet["candidate_record_id"],
        "decision": "HOLD_FOR_MORE_EVIDENCE",
        "reviewer_name": "REQUIRED_REVIEWER_NAME",
        "reviewer_role": "REQUIRED_REVIEWER_ROLE",
        "decision_timestamp": "REQUIRED_ISO8601_TIMESTAMP",
        "rationale": "REQUIRED",
        "approved_fields": [],
        "excluded_fields": [],
        "approved_applicability": {"materials": [], "regimes": [], "operating_conditions": []},
        "approved_limitations": [],
        "required_warnings": list(packet.get("required_warning_candidates", [])),
        "unresolved_nonblocking_items": [],
        "blocking_items": list(packet.get("unresolved_fields", [])),
        "review_date": None,
        "explicit_confirmation": "REQUIRED_EXPLICIT_CONFIRMATION",
        "packet_signature": packet["packet_signature"],
        "schema_version": packet["schema_version"].replace("packet", "decision"),
        "authoritative": False,
    }


def _reviewer_checklist(packet: dict[str, Any]) -> str:
    return "\n".join(
        [
            "# Reviewer Checklist",
            "",
            "- Confirm the equation text matches the cited source exactly.",
            "- Confirm every approved field is inside the packet's cited evidence scope.",
            "- Do not broaden materials, regimes, units, ranges, or conditions beyond the packet.",
            "- Preserve every required warning if any approval is granted.",
            "- Do not approve while blocking issues remain unresolved.",
            f"- Use the exact confirmation text if you complete a decision: `{REQUIRED_CONFIRMATION_TEXT}`",
        ]
    )


def _synthetic_human_decision(packet: dict[str, Any]) -> dict[str, Any]:
    return {
        "decision_id": "synthetic_approval_decision_recoil_pressure",
        "approval_packet_id": packet["approval_packet_id"],
        "candidate_record_id": packet["candidate_record_id"],
        "decision": "APPROVE_WITH_LIMITATIONS",
        "reviewer_name": "Synthetic PI Reviewer",
        "reviewer_role": "synthetic_test_only",
        "decision_timestamp": "2026-07-24T12:00:00Z",
        "rationale": "Synthetic evaluation fixture for the explicit approval to governed promotion pipeline.",
        "approved_fields": ["equation_text", "variables", "parameters", "required_inputs", "implementation_procedure"],
        "excluded_fields": [],
        "approved_applicability": dict(packet.get("allowed_applicability", {})),
        "approved_limitations": ["SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE"],
        "required_warnings": list(dict.fromkeys(list(packet.get("required_warning_candidates", [])) + ["SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE"])),
        "unresolved_nonblocking_items": [],
        "blocking_items": [],
        "review_date": None,
        "explicit_confirmation": REQUIRED_CONFIRMATION_TEXT,
        "packet_signature": packet["packet_signature"],
        "schema_version": packet["schema_version"].replace("packet", "decision"),
        "authoritative": True,
    }


def _build_c2_packet(proposal: dict[str, Any], retrieval_result: dict[str, Any], answer: dict[str, Any], *, execution_mode: str) -> dict[str, Any]:
    bundle = None
    selected_bundle_id = (proposal.get("selected_model") or {}).get("bundle_id")
    for item in retrieval_result.get("support_bundles", []):
        if item.get("bundle_id") == selected_bundle_id:
            bundle = item
            break
    return {
        "packet_id": f"{proposal['proposal_id']}_verification_packet",
        "implementation_proposal": proposal,
        "engineering_request": {"request_id": proposal["request_id"], "original_query": proposal["original_query"]},
        "retrieval_result": retrieval_result,
        "support_bundles": list(retrieval_result.get("support_bundles", [])),
        "selected_support_bundle": bundle,
        "grounded_answer": answer,
        "governed_equation_record": _governed_equation_record(bundle),
        "related_graph_nodes": list((bundle or {}).get("graph_nodes", [])),
        "related_graph_edges": list((bundle or {}).get("graph_edges", [])),
        "verification_metadata": dict(proposal.get("verification_summary", {})),
        "governance_metadata": dict(proposal.get("governance_summary", {})),
        "provenance_metadata": dict(proposal.get("provenance", {})),
        "traceability": dict(answer.get("traceability", {}) or proposal.get("provenance", {})),
        "known_inputs_supplied": list(proposal.get("known_inputs_supplied", [])),
        "missing_required_inputs": list(proposal.get("missing_required_inputs", [])),
        "approved_limitations": list(proposal.get("approved_limitations", [])),
        "required_warnings": list(proposal.get("required_warnings", [])),
        "evidence_references": list(proposal.get("evidence_references", [])),
        "graph_references": _graph_references(bundle),
        "synthetic_evaluation": execution_mode != "REAL_GOVERNED",
        "execution_mode": execution_mode,
        "source_artifacts": {"phase3c3_generated": True},
    }


def run_phase3c3_workflow(output_root: Path | None = None) -> dict[str, Any]:
    from app.streamlit_engineering import execute_governed_query
    from src.engineering_graph_retrieval.retrieval import retrieve_engineering_knowledge
    from src.grounded_engineering_answer.answer_builder import build_answer_from_retrieval_result
    from src.engineering_implementer.implementer import build_proposal_from_retrieval_result
    from src.engineering_implementation_verifier.verifier import build_verification_result

    root = output_root or OUTPUT_ROOT
    dirs = _dirs(root)
    before = snapshot_protected_paths()

    real_generation = generate_real_review_artifacts(output_root=root)
    real_packet = real_generation["packet"]
    blank_template_errors = real_generation["blank_template_errors"]

    synthetic_context = build_synthetic_candidate_context()
    synthetic_packet = build_human_approval_packet(synthetic_context, data_mode=SYNTHETIC_MODE)
    synthetic_packet_errors = validate_human_approval_packet(synthetic_packet)
    if synthetic_packet_errors:
        raise ValueError("Invalid synthetic human approval packet:\n- " + "\n- ".join(synthetic_packet_errors))
    synthetic_decision = _synthetic_human_decision(synthetic_packet)
    synthetic_decision_errors = validate_human_approval_decision(synthetic_decision, packet=synthetic_packet, mode=SYNTHETIC_MODE)
    if synthetic_decision_errors:
        raise ValueError("Invalid synthetic human approval decision:\n- " + "\n- ".join(synthetic_decision_errors))
    promotion_decision, promotion_plan = build_promotion_plan_from_human_approval(
        synthetic_packet,
        synthetic_decision,
        bundle=synthetic_context["bundle"],
        graph_output_root=dirs["synthetic_graph"],
    )
    graph_version = None
    if promotion_plan is not None:
        graph_version = apply_promotion_plan(promotion_plan, graph_output_root=dirs["synthetic_graph"])

    retrieval_result = model_to_dict(
        retrieve_engineering_knowledge(
            "How is recoil pressure modeled?",
            output_root=dirs["synthetic_graph"],
            data_mode=DATA_MODE_SYNTHETIC,
            mode=DEFAULT_RETRIEVAL_MODE,
        )
    )
    answer = build_answer_from_retrieval_result(
        retrieval_result,
        retrieval_result_path=str(dirs["synthetic_downstream"] / "synthetic_retrieval_result.json"),
        execution_mode=ANSWER_SYNTHETIC_EXECUTION_MODE,
    )
    _request_document, _packet_document, proposal_renderables = build_proposal_from_retrieval_result(
        retrieval_result,
        retrieval_result_path=str(dirs["synthetic_downstream"] / "synthetic_retrieval_result.json"),
        execution_mode=IMPLEMENTER_SYNTHETIC_EXECUTION_MODE,
    )
    proposal = json.loads(proposal_renderables["proposal"])
    c2_packet = _build_c2_packet(proposal, retrieval_result, answer, execution_mode=VERIFIER_SYNTHETIC_EXECUTION_MODE)
    verification = build_verification_result(c2_packet)
    streamlit_execution = execute_governed_query(
        {
            "question": "How is recoil pressure modeled?",
            "material": "SYNTHETIC_ALLOY_A",
            "comparison_requested": True,
            "maximum_models": 2,
        },
        graph_output_root=dirs["synthetic_graph"],
        retrieval_output_root=dirs["synthetic_downstream"] / "streamlit_retrieval",
        answer_output_root=dirs["synthetic_downstream"] / "streamlit_answers",
        data_mode=DATA_MODE_SYNTHETIC,
        developer_allow_synthetic=True,
    )

    write_json_document(synthetic_packet, dirs["synthetic_packets"] / f"{SYNTHETIC_PILOT_SLUG}_approval_packet.json")
    write_markdown(render_packet_markdown(synthetic_packet), dirs["synthetic_packets"] / f"{SYNTHETIC_PILOT_SLUG}_approval_packet.md")
    write_json_document(synthetic_decision, dirs["synthetic_decisions"] / f"{SYNTHETIC_PILOT_SLUG}_decision.json")
    write_json_document(promotion_decision, dirs["synthetic_promotions"] / f"{SYNTHETIC_PILOT_SLUG}_promotion_decision.json")
    write_json_document(promotion_plan, dirs["synthetic_promotions"] / f"{SYNTHETIC_PILOT_SLUG}_promotion_plan.json")
    write_json_document(retrieval_result, dirs["synthetic_downstream"] / "synthetic_retrieval_result.json")
    write_json_document(answer, dirs["synthetic_downstream"] / "synthetic_answer.json")
    write_json_document(proposal, dirs["synthetic_downstream"] / "synthetic_implementation_proposal.json")
    write_json_document(c2_packet, dirs["synthetic_downstream"] / "synthetic_implementation_verification_packet.json")
    write_json_document(verification, dirs["synthetic_downstream"] / "synthetic_implementation_verification.json")
    write_json_document(streamlit_execution, dirs["synthetic_downstream"] / "synthetic_streamlit_execution.json")
    write_json_document({"packet": synthetic_packet, "decision": synthetic_decision}, dirs["synthetic_fixtures"] / f"{SYNTHETIC_PILOT_SLUG}_fixture.json")

    after = snapshot_protected_paths()
    checksum_audit = compare_snapshots(before, after)
    result = {
        "real_packet_generated": True,
        "real_promotion_eligible": False,
        "real_blank_template_rejected": bool(blank_template_errors),
        "real_blank_template_errors": blank_template_errors,
        "synthetic_graph_version": graph_version,
        "synthetic_retrieval_candidate_count": retrieval_result.get("eligible_candidate_count"),
        "synthetic_answer_outcome": answer.get("outcome"),
        "synthetic_implementer_state": proposal.get("recommendation_state"),
        "synthetic_verification_status": verification.get("overall_status"),
        "synthetic_streamlit_selected_model": (streamlit_execution.get("selected_model") or {}).get("candidate_name"),
        "protected_paths_unchanged": checksum_audit["unchanged"],
        "changed_protected_paths": checksum_audit["changed_paths"],
        "schema_version": APPROVAL_RESULT_SCHEMA_VERSION,
    }
    result_errors = validate_approval_result(result)
    if result_errors:
        raise ValueError("Invalid Phase 3C3 approval result:\n- " + "\n- ".join(result_errors))
    write_json_document({"before": before, "after": after, "comparison": checksum_audit}, dirs["diagnostics"] / "protected_checksums.json")
    write_json_document(result, dirs["diagnostics"] / "summary.json")
    write_markdown(build_diagnostics_markdown(result), dirs["diagnostics"] / "summary.md")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate real review artifacts or apply an explicit human approval decision.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    generate_parser = subparsers.add_parser("generate-real-review", help="Generate the real review packet and blank decision template.")
    generate_parser.add_argument("--output-root", type=Path, default=OUTPUT_ROOT)

    apply_parser = subparsers.add_parser("apply-human-decision", help="Validate and apply a completed human decision artifact.")
    apply_parser.add_argument("--decision-file", type=Path, required=True)
    apply_parser.add_argument("--output-root", type=Path, default=OUTPUT_ROOT)
    apply_parser.add_argument("--graph-output-root", type=Path, default=GRAPH_OUTPUT_ROOT)

    workflow_parser = subparsers.add_parser("run-phase3c3-workflow", help="Run the existing synthetic Phase 3C3 workflow.")
    workflow_parser.add_argument("--output-root", type=Path, default=OUTPUT_ROOT)

    args = parser.parse_args()
    if args.command == "generate-real-review":
        result = generate_real_review_artifacts(output_root=args.output_root)
        print(json.dumps({"packet_path": str(result["packet_path"]), "template_path": str(result["template_path"])}, indent=2))
        return
    if args.command == "apply-human-decision":
        result = apply_real_human_decision(args.decision_file, output_root=args.output_root, graph_output_root=args.graph_output_root)
        print(json.dumps({"graph_version": result["graph_version"], "decision_path": str(result["decision_path"])}, indent=2))
        return
    result = run_phase3c3_workflow(output_root=args.output_root)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
