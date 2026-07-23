"""Review-only and explicit-approval orchestration for Phase 3B4."""

from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from pathlib import Path
from typing import Any

from src.engineering_knowledge_graph.change_plan import GraphChangePlan
from src.engineering_knowledge_graph.constants import GRAPH_OUTPUT_ROOT
from src.engineering_knowledge_graph.materializer import _apply_change_plan, _load_current_snapshot, _persist_snapshot
from src.engineering_knowledge_graph.serialization import load_current_engineering_graph

from .approval_policy import validate_decision_semantics
from .audit_models import PromotionDecisionKind, PromotionResult
from .constants import (
    ANSWER_OUTPUT_ROOT,
    BUILDER_OUTPUT_ROOT,
    CONTROLLER_OUTPUT_ROOT,
    EXPLICIT_APPROVAL_MODE,
    GRAPH_OUTPUT_ROOT as PROMOTION_GRAPH_OUTPUT_ROOT,
    OUTPUT_ROOT,
    RETRIEVAL_OUTPUT_ROOT,
    REVIEW_ONLY_MODE,
    VERIFIER_OUTPUT_ROOT,
)
from .diagnostics import build_diagnostics_markdown, summarize_promotion_run
from .evidence_assessment import classify_hold_reasons
from .proposal_loader import load_explicit_promotion_decisions, load_real_proposal_bundles
from .promotion_plan import build_graph_promotion_plan
from .readiness_scoring import assess_promotion_readiness
from .review_packet import build_review_packet
from .serialization import as_document, write_json_document, write_markdown


def _ensure_dirs(root: Path) -> dict[str, Path]:
    directories = {
        "audits": root / "audits",
        "review_packets": root / "review_packets",
        "candidate_decisions": root / "candidate_decisions",
        "approved_decisions": root / "approved_decisions",
        "promotion_plans": root / "promotion_plans",
        "promotion_results": root / "promotion_results",
        "diagnostics": root / "diagnostics",
        "review_reports": root / "review_reports",
        "comparisons": root / "comparisons",
    }
    for path in directories.values():
        path.mkdir(parents=True, exist_ok=True)
    return directories


def _hash_file(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def _directory_hash_listing(root: Path) -> list[dict[str, Any]]:
    if not root.exists():
        return []
    files = [path for path in sorted(root.rglob("*")) if path.is_file()]
    return [
        {
            "path": path.as_posix(),
            "sha256": _hash_file(path),
            "size_bytes": path.stat().st_size,
        }
        for path in files
    ]


def _write_checksum_audit(root: Path) -> dict[str, Any]:
    streamlit_targets = [
        item
        for path in [
            Path("app") / "streamlit_app.py",
            Path("app") / "streamlit_engineering.py",
            Path("app") / "streamlit_components",
        ]
        for item in (_directory_hash_listing(path) if path.is_dir() else ([{"path": path.as_posix(), "sha256": _hash_file(path), "size_bytes": path.stat().st_size}] if path.exists() else []))
    ]
    checksum_audit = {
        "builder_outputs": _directory_hash_listing(BUILDER_OUTPUT_ROOT),
        "verifier_outputs": _directory_hash_listing(VERIFIER_OUTPUT_ROOT),
        "controller_outputs": _directory_hash_listing(CONTROLLER_OUTPUT_ROOT),
        "governed_graph_outputs": _directory_hash_listing(PROMOTION_GRAPH_OUTPUT_ROOT),
        "phase3b1_outputs": _directory_hash_listing(RETRIEVAL_OUTPUT_ROOT),
        "phase3b2_outputs": _directory_hash_listing(ANSWER_OUTPUT_ROOT),
        "phase3b3_streamlit_files": streamlit_targets,
        "legacy_retrieval_source_files": _directory_hash_listing(Path("src") / "engineering_graph_retrieval"),
        "legacy_answer_source_files": _directory_hash_listing(Path("src") / "grounded_engineering_answer"),
    }
    write_json_document(checksum_audit, _ensure_dirs(root)["diagnostics"] / "checksum_audit.json")
    return checksum_audit


def _audit_bundle(bundle: dict[str, Any]) -> dict[str, Any]:
    record = bundle["record"]
    annotations = bundle["reviewed_proposal"]["original_proposal"]["proposed_payload"].get("field_support_annotations", [])
    field_support_summary = {
        "direct": [item["field_path"] for item in annotations if item.get("label") == "direct"],
        "inferred": [item["field_path"] for item in annotations if item.get("label") == "inferred"],
        "unknown": [item["field_path"] for item in annotations if item.get("label") == "unknown"],
    }
    verifier_status_by_category = {
        item["category"]: item["status"]
        for item in bundle["verification_result"].get("category_results", [])
    }
    return {
        "proposal_id": bundle["proposal_id"],
        "record_id": bundle["record_id"],
        "paper_id": record.get("provenance", {}).get("paper_id", ""),
        "page": record.get("provenance", {}).get("page"),
        "section_name": record.get("provenance", {}).get("section_name"),
        "chunk_id": record.get("provenance", {}).get("chunk_id"),
        "equation_or_model_name": record.get("name"),
        "equation_text": record.get("original_equation"),
        "purpose": record.get("purpose"),
        "physical_meaning": record.get("physical_meaning"),
        "inputs": list(record.get("inputs", [])),
        "outputs": list(record.get("outputs", [])),
        "variables": list(record.get("variables", [])),
        "parameters": list(record.get("parameters", [])),
        "assumptions": list(record.get("assumptions", [])),
        "initial_conditions": list(record.get("initial_conditions", [])),
        "boundary_conditions": list(record.get("boundary_conditions", [])),
        "applicable_materials": list(record.get("applicable_materials", [])),
        "applicable_regimes": list(record.get("applicable_regimes", [])),
        "validity_conditions": list(record.get("validity_conditions", [])),
        "invalidity_conditions": list(record.get("invalidity_conditions", [])),
        "implementation_procedure": list(record.get("implementation_procedure", [])),
        "numerical_considerations": list(record.get("numerical_considerations", [])),
        "evidence_coverage": {
            "evidence_count": len(record.get("evidence", [])),
            "evidence_ids": [item.get("evidence_id") for item in record.get("evidence", [])],
        },
        "provenance_completeness": {
            "paper_id": bool(record.get("provenance", {}).get("paper_id")),
            "page": record.get("provenance", {}).get("page") is not None,
            "section_name": bool(record.get("provenance", {}).get("section_name")),
            "chunk_id": bool(record.get("provenance", {}).get("chunk_id")),
            "source_file": bool(record.get("provenance", {}).get("source_file")),
        },
        "field_support_summary": field_support_summary,
        "verifier_status_by_category": verifier_status_by_category,
        "controller_decision": bundle["controller_decision"].get("action"),
        "controller_reasoning_summary": bundle["controller_decision"].get("reasoning_summary"),
        "controller_requested_revisions": list(bundle["controller_decision"].get("requested_revisions", [])),
        "linked_artifacts": {
            "builder_packet_id": bundle["source_builder_packet_id"],
            "reviewed_proposal_id": bundle["reviewed_proposal_id"],
            "verification_result_id": bundle["verification_result_id"],
            "controller_packet_id": bundle["controller_packet_id"],
            "controller_decision_id": bundle["controller_decision_id"],
            "pending_item": bundle.get("pending_item", {}),
        },
    }


def _write_real_review_outputs(root: Path, bundles: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    dirs = _ensure_dirs(root)
    audits: list[dict[str, Any]] = []
    readinesses: list[dict[str, Any]] = []
    packets: list[dict[str, Any]] = []
    for bundle in bundles:
        audit = _audit_bundle(bundle)
        gaps = classify_hold_reasons(bundle)
        readiness = assess_promotion_readiness(bundle, gaps)
        packet = build_review_packet(bundle, readiness, gaps)
        audits.append(audit | {"hold_reasons": gaps})
        readinesses.append(readiness)
        packets.append(as_document(packet))
        write_json_document(audit | {"hold_reasons": gaps}, dirs["audits"] / f"{bundle['proposal_id']}.json")
        write_json_document(readiness, dirs["candidate_decisions"] / f"{bundle['proposal_id']}_candidate_decision.json")
        write_json_document(packet.packet, dirs["review_packets"] / f"{bundle['proposal_id']}.json")
        write_markdown(packet.markdown, dirs["review_packets"] / f"{bundle['proposal_id']}.md")
    return audits, readinesses, packets


def _apply_explicit_approvals(
    root: Path,
    bundles: list[dict[str, Any]],
    *,
    graph_output_root: Path,
    decisions_root: Path,
) -> tuple[list[dict[str, Any]], str | None]:
    dirs = _ensure_dirs(root)
    decision_documents = load_explicit_promotion_decisions(decisions_root)
    if not decision_documents:
        raise ValueError("EXPLICIT_APPROVAL mode requires decision artifacts.")

    bundle_by_record = {bundle["record_id"]: bundle for bundle in bundles}
    plans: list[dict[str, Any]] = []
    eligible_plans: list[dict[str, Any]] = []
    for document in decision_documents:
        bundle = bundle_by_record.get(document.get("record_id"))
        if bundle is None:
            raise ValueError(f"No audited proposal bundle found for record {document.get('record_id')!r}.")
        errors = validate_decision_semantics(document, bundle=bundle)
        if errors:
            raise ValueError("Invalid explicit promotion decision:\n- " + "\n- ".join(errors))
        if document["decision"] in {
            PromotionDecisionKind.APPROVE.value,
            PromotionDecisionKind.APPROVE_WITH_LIMITATIONS.value,
        }:
            plan = build_graph_promotion_plan(bundle, document, graph_output_root=graph_output_root)
            plans.append(plan)
            write_json_document(plan, dirs["promotion_plans"] / f"{plan['promotion_plan_id']}.json")
            if plan["eligible_for_apply"]:
                eligible_plans.append(plan)
        write_json_document(document, dirs["approved_decisions"] / f"{document['promotion_decision_id']}.json")

    if not eligible_plans:
        return plans, None

    base_snapshot = _load_current_snapshot(graph_output_root)
    working = deepcopy(base_snapshot)
    current_view = load_current_engineering_graph(output_root=graph_output_root)
    pending_items = [
        item
        for item in current_view.list_pending_items()
        if item.get("source_record_id") not in {plan["record_id"] for plan in eligible_plans}
    ]
    rejected_items = current_view.list_rejected_items()
    graph_version = None
    for plan in eligible_plans:
        wrapped_plan = GraphChangePlan(**plan["materialization_change_plan"])
        graph_version = wrapped_plan.nodes_to_add[0].get("introduced_in_version") if wrapped_plan.nodes_to_add else graph_version
        working = _apply_change_plan(working, wrapped_plan, graph_version=graph_version or "")
    versions_created, _checksum_status = _persist_snapshot(graph_output_root, working, pending_items, rejected_items)
    created_version = versions_created[0] if versions_created else None
    return plans, created_version


def run_real_promotion_workflow(
    *,
    mode: str = REVIEW_ONLY_MODE,
    output_root: Path = OUTPUT_ROOT,
    graph_output_root: Path = GRAPH_OUTPUT_ROOT,
    decisions_root: Path | None = None,
) -> dict[str, Any]:
    root = output_root
    _write_checksum_audit(root)
    bundles = load_real_proposal_bundles(graph_output_root=graph_output_root)
    audits, readinesses, packets = _write_real_review_outputs(root, bundles)
    created_version = None
    plans: list[dict[str, Any]] = []
    explicit_decisions_loaded = 0
    if mode == EXPLICIT_APPROVAL_MODE:
        plans, created_version = _apply_explicit_approvals(
            root,
            bundles,
            graph_output_root=graph_output_root,
            decisions_root=decisions_root or (_ensure_dirs(root)["approved_decisions"]),
        )
        explicit_decisions_loaded = len(load_explicit_promotion_decisions(decisions_root or (_ensure_dirs(root)["approved_decisions"])))
    diagnostics = summarize_promotion_run(
        bundles=bundles,
        audits=audits,
        readinesses=readinesses,
        explicit_decisions_loaded=explicit_decisions_loaded,
        promotion_plans=plans,
        graph_version_created=created_version,
    )
    write_json_document(diagnostics, _ensure_dirs(root)["diagnostics"] / "summary.json")
    write_markdown(build_diagnostics_markdown(diagnostics), _ensure_dirs(root)["diagnostics"] / "summary.md")
    review_report = [
        "# Real Engineering Knowledge Promotion Review",
        "",
        f"- Proposals audited: {diagnostics['proposals_audited']}",
        f"- Review packets generated: {diagnostics['review_packets_generated']}",
        f"- Explicit decisions loaded: {diagnostics['explicit_decisions_loaded']}",
        f"- Graph version created: {diagnostics['graph_version_created'] or 'none'}",
        "",
        "## Pilot recommendations",
    ]
    for item in diagnostics["pilot_candidates"]:
        review_report.append(f"- {item['record_name']} ({item['record_id']}): {item['why_selected']}")
    write_markdown("\n".join(review_report), _ensure_dirs(root)["review_reports"] / "review_report.md")
    result = PromotionResult(
        mode=mode,
        proposals_audited=len(bundles),
        review_packets_generated=len(packets),
        explicit_decisions_loaded=explicit_decisions_loaded,
        graph_plans_created=len(plans),
        graph_plans_applied=sum(1 for plan in plans if plan.get("eligible_for_apply")),
        graph_version_created=created_version,
        promoted_record_ids=[plan["record_id"] for plan in plans if plan.get("eligible_for_apply")],
        approved_with_limitations_record_ids=[
            plan["record_id"]
            for plan in plans
            if plan.get("required_limitations")
        ],
        diagnostics=diagnostics,
    )
    result_document = as_document(result)
    write_json_document(result_document, _ensure_dirs(root)["promotion_results"] / "result.json")
    return result_document
