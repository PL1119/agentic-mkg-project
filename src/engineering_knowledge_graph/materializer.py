"""Governed materialization of accepted engineering knowledge into an isolated graph."""

from __future__ import annotations

import argparse
import hashlib
import json
from copy import deepcopy
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict, write_json_file
from src.engineering_knowledge.serialization import load_json_file

from .change_plan import GraphChangePlan, PendingItem, RejectedItem
from .constants import (
    APPLY_MODE,
    CONTROLLER_OUTPUT_ROOT,
    DEFAULT_MODE,
    GRAPH_ACTOR,
    GRAPH_OUTPUT_ROOT,
    REAL_RUN_LABEL,
    SYNTHETIC_RUN_LABEL,
)
from .deduplication import detect_exact_edge_duplicate, detect_exact_node_duplicate, find_potential_duplicate_signals
from .diagnostics import build_diagnostics_markdown, build_review_report_markdown, summarize_materialization_run
from .edge_models import GraphEdge, RelationType, generate_graph_edge_id
from .graph_model import GraphSnapshot, GraphVersionManifest
from .node_models import GraphNode, NodeType, generate_graph_node_id
from .serialization import export_graph_csv, export_graph_graphml, load_graph_snapshot, write_graph_snapshot
from .validation import (
    validate_change_plan_document,
    validate_graph_edge_document,
    validate_graph_node_document,
    validate_pending_item_document,
    validate_snapshot_integrity,
)
from .versioning import compute_snapshot_checksum, next_graph_version, rollback_to_version, write_snapshot_bundle


def _now_timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _normalize(value: Any) -> str:
    return " ".join(str(value or "").strip().lower().split())


def _stable_hash(parts: list[Any]) -> str:
    payload = json.dumps(parts, ensure_ascii=True, separators=(",", ":"), sort_keys=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:12]


def generate_change_plan_id(*, base_graph_version: str | None, controller_decision_id: str, operation: str, source_record_id: str) -> str:
    return f"change_plan_{_stable_hash([_normalize(base_graph_version), _normalize(controller_decision_id), _normalize(operation), _normalize(source_record_id)])}"


def inspect_phase3a4_outputs() -> dict[str, Any]:
    packets_dir = CONTROLLER_OUTPUT_ROOT / "packets"
    decisions_dir = CONTROLLER_OUTPUT_ROOT / "decisions"
    traceability_dir = CONTROLLER_OUTPUT_ROOT / "traceability"
    return {
        "selected_input_unit": "controller_packet_plus_decision",
        "artifact_counts": {
            "controller_packets": len(list(packets_dir.glob("*.json"))),
            "controller_decisions": len(list(decisions_dir.glob("*.json"))),
            "traceability_records": len(list(traceability_dir.glob("*.json"))),
        },
        "selection_rationale": [
            "Controller packets preserve reviewed proposals, verification results, and record payloads in one deterministic bundle.",
            "Controller decisions provide the gating action that Phase 3A5 must obey without weakening prior governance.",
            "Separate traceability artifacts are reused as audit corroboration, not as the sole source of scientific content.",
        ],
        "reused_conventions": [
            "networkx.MultiDiGraph for directed multigraph structure",
            "GraphML and CSV as portable exports",
            "deterministic file-based IDs and JSON artifacts",
        ],
        "unsuitable_conventions": [
            "flat production node schema lacks lifecycle, governance, and evidence depth",
            "production graph relation labels are too retrieval-oriented for engineering knowledge contracts",
            "HTML detail-panel content is not an acceptable scientific source of truth",
        ],
    }


def _load_current_snapshot(output_root: Path) -> GraphSnapshot:
    snapshot_path = output_root / "current" / "snapshot.json"
    if not snapshot_path.exists():
        return GraphSnapshot(graph_version=None, parent_version=None, snapshot_id="engineering_graph_empty")
    return load_graph_snapshot(snapshot_path)


def _load_real_inputs() -> list[dict[str, Any]]:
    packets_dir = CONTROLLER_OUTPUT_ROOT / "packets"
    decisions_dir = CONTROLLER_OUTPUT_ROOT / "decisions"
    traceability_dir = CONTROLLER_OUTPUT_ROOT / "traceability"
    decision_by_packet = {}
    for path in decisions_dir.glob("*.json"):
        payload = load_json_file(path)
        decision_by_packet[payload["controller_packet_id"]] = payload
    traceability_by_decision = {}
    for path in traceability_dir.glob("*.json"):
        payload = load_json_file(path)
        traceability_by_decision[payload["decision_id"]] = payload
    items = []
    for path in sorted(packets_dir.glob("*.json")):
        packet = load_json_file(path)
        decision = decision_by_packet.get(packet["controller_packet_id"])
        merged_traceability = deepcopy(packet.get("traceability", {}))
        merged_traceability.update(traceability_by_decision.get(decision["decision_id"], {}) if decision else {})
        if "provenance" not in merged_traceability and packet.get("traceability", {}).get("provenance"):
            merged_traceability["provenance"] = deepcopy(packet["traceability"]["provenance"])
        record = packet["reviewed_proposal"]["original_proposal"]["proposed_payload"]["record"]
        items.append(
            {
                "controller_packet_id": packet["controller_packet_id"],
                "controller_packet": packet,
                "controller_decision_id": decision["decision_id"] if decision else "",
                "controller_decision": decision or {"action": "INVALID", "reasoning_summary": "Missing controller decision artifact."},
                "traceability": merged_traceability,
                "reviewed_proposal": packet["reviewed_proposal"],
                "verification_result": packet["verification_result"],
                "record": record,
                "proposal_id": packet["reviewed_proposal_id"],
                "source_record_id": packet["subject_record_id"],
                "verification_result_id": packet["verification_result_id"],
                "paper_id": packet["traceability"].get("paper_id", ""),
                "page": packet["traceability"].get("page", ""),
                "record_name": record.get("name", ""),
                "evidence_references": packet.get("evidence_references", []),
            }
        )
    return items


def _load_synthetic_case_specs() -> list[dict[str, Any]]:
    fixture_path = Path("tests/engineering_knowledge_graph/fixtures/synthetic_controller_cases.json")
    if not fixture_path.exists():
        return []
    return json.loads(fixture_path.read_text(encoding="utf-8"))


def _apply_mutations(base: dict[str, Any], mutations: list[dict[str, Any]]) -> dict[str, Any]:
    payload = json.loads(json.dumps(base))
    for mutation in mutations:
        target = payload
        path = mutation["path"].split(".")
        for part in path[:-1]:
            target = target[int(part)] if part.isdigit() else target[part]
        last = int(path[-1]) if path[-1].isdigit() else path[-1]
        if mutation["op"] == "set":
            target[last] = mutation.get("value")
        elif mutation["op"] == "remove":
            if isinstance(last, int):
                del target[last]
            else:
                target.pop(last, None)
        else:
            raise ValueError(f"Unsupported mutation op {mutation['op']!r}")
    return payload


def build_synthetic_inputs() -> list[dict[str, Any]]:
    real_items = _load_real_inputs()
    base_by_record = {item["source_record_id"]: item for item in real_items}
    synthetic_items: list[dict[str, Any]] = []
    for spec in _load_synthetic_case_specs():
        base = deepcopy(base_by_record[spec["base_record_id"]])
        item = _apply_mutations(base, spec.get("mutations", []))
        profile = spec.get("profile")
        if profile == "accept_clean":
            item["controller_decision"]["action"] = "ACCEPT"
            item["controller_decision"]["reasoning_summary"] = "Synthetic ACCEPT for clean materialization."
            item["reviewed_proposal"]["verifier_recommendation"] = "verified"
            item["verification_result"]["recommended_lifecycle_status"] = "verified"
            item["verification_result"]["overall_status"] = "verified"
            item["requested_revisions"] = []
            item["controller_decision"]["requested_revisions"] = []
            item["record"]["applicable_materials"] = ["SYNTHETIC_ALLOY_A"]
            item["record"]["initial_conditions"] = [{"condition_type": "initial_condition", "description": "synthetic initial condition", "directly_extracted": True, "evidence": item["evidence_references"][:1], "structured_range": None}]
            item["record"]["boundary_conditions"] = [{"condition_type": "boundary_condition", "description": "synthetic boundary condition", "directly_extracted": True, "evidence": item["evidence_references"][:1], "structured_range": None}]
            for category in item["verification_result"]["category_results"]:
                category["status"] = "supported"
                category["severity"] = "informational"
                category["required_follow_up"] = []
        elif profile == "accept_multi_node":
            item["controller_decision"]["action"] = "ACCEPT"
            item["controller_decision"]["reasoning_summary"] = "Synthetic ACCEPT producing multiple scientific nodes."
            item["reviewed_proposal"]["verifier_recommendation"] = "verified"
            item["verification_result"]["recommended_lifecycle_status"] = "verified"
            item["verification_result"]["overall_status"] = "verified"
            item["requested_revisions"] = []
            item["controller_decision"]["requested_revisions"] = []
            item["record"]["applicable_materials"] = ["SYNTHETIC_ALLOY_A", "SYNTHETIC_ALLOY_B"]
            item["record"]["inputs"] = [{"name": "synthetic input temperature", "symbol": "T_syn", "role": "input", "description": "Synthetic input temperature", "unit": {"unit_text": "K"}, "value": None, "source_evidence": item["evidence_references"][:1]}]
            item["record"]["parameters"] = [{"name": "synthetic coefficient", "symbol": "C_syn", "description": "Synthetic parameter", "unit": {"unit_text": "1"}, "calibration_requirement": None, "known_range": None, "source_evidence": item["evidence_references"][:1]}]
            item["record"]["validity_conditions"] = [{"condition_type": "validity_condition", "description": "synthetic valid under steady state", "directly_extracted": False, "evidence": item["evidence_references"][:1], "structured_range": None}]
            for category in item["verification_result"]["category_results"]:
                category["status"] = "supported"
                category["severity"] = "informational"
                category["required_follow_up"] = []
        elif profile == "request_revision":
            item["controller_decision"]["action"] = "REQUEST_REVISION"
            item["controller_decision"]["reasoning_summary"] = "Synthetic revision request."
            item["controller_decision"]["requested_revisions"] = ["Clarify synthetic limitation."]
            item["requested_revisions"] = ["Clarify synthetic limitation."]
            item["reviewed_proposal"]["verifier_recommendation"] = "verified_with_limitations"
            item["verification_result"]["recommended_lifecycle_status"] = "verified_with_limitations"
            for category in item["verification_result"]["category_results"]:
                category["status"] = "supported"
                category["severity"] = "informational"
                category["required_follow_up"] = []
            item["verification_result"]["category_results"][0]["status"] = "supported_with_limitations"
        elif profile == "reject":
            item["controller_decision"]["action"] = "REJECT"
            item["controller_decision"]["reasoning_summary"] = "Synthetic rejection."
        elif profile == "malformed":
            item["controller_decision"].pop("action", None)
        elif profile == "broken_traceability":
            item["controller_decision"]["action"] = "ACCEPT"
            item["controller_decision"]["reasoning_summary"] = "Synthetic accept with broken traceability."
            item["traceability"]["source_file"] = None
            item["traceability"].setdefault("provenance", {})
            item["traceability"]["provenance"]["source_file"] = None
        elif profile == "conflicting_update":
            item["controller_decision"]["action"] = "ACCEPT"
            item["controller_decision"]["reasoning_summary"] = "Synthetic conflicting accept."
            item["reviewed_proposal"]["verifier_recommendation"] = "verified"
            item["verification_result"]["recommended_lifecycle_status"] = "verified"
            item["verification_result"]["overall_status"] = "verified"
            item["record"]["name"] = "Synthetic conflicting label"
            for category in item["verification_result"]["category_results"]:
                category["status"] = "supported"
                category["severity"] = "informational"
                category["required_follow_up"] = []
        elif profile == "deprecate_record":
            item["controller_decision"]["action"] = "ACCEPT"
            item["controller_decision"]["reasoning_summary"] = "Synthetic deprecation plan."
            item["reviewed_proposal"]["original_proposal"]["operation"] = "DEPRECATE_RECORD"
            item["reviewed_proposal"]["verifier_recommendation"] = "verified"
            item["verification_result"]["recommended_lifecycle_status"] = "verified"
            item["verification_result"]["overall_status"] = "verified"
            for category in item["verification_result"]["category_results"]:
                category["status"] = "supported"
                category["severity"] = "informational"
                category["required_follow_up"] = []
        item["synthetic_case_id"] = spec["case_id"]
        item["synthetic_label"] = spec["label"]
        item["materialization_authority"] = "SYNTHETIC_HUMAN_APPROVAL"
        item["controller_decision"]["decision_id"] = f"synthetic_{spec['case_id']}"
        item["controller_decision_id"] = item["controller_decision"]["decision_id"]
        item["controller_packet_id"] = f"synthetic_packet_{spec['case_id']}"
        item["controller_packet"]["controller_packet_id"] = item["controller_packet_id"]
        item["controller_packet"]["reviewed_proposal_id"] = item["proposal_id"]
        synthetic_items.append(item)
    return synthetic_items


def _annotation_map(reviewed_proposal: dict[str, Any]) -> dict[str, dict[str, Any]]:
    annotations = reviewed_proposal["original_proposal"]["proposed_payload"].get("field_support_annotations", [])
    return {item["field_path"]: item for item in annotations}


def _condition_iter(record: dict[str, Any]) -> list[tuple[str, dict[str, Any], str]]:
    buckets = [
        ("assumptions", "REQUIRES_CONDITION", "assumption"),
        ("initial_conditions", "REQUIRES_CONDITION", "initial_condition"),
        ("boundary_conditions", "REQUIRES_CONDITION", "boundary_condition"),
        ("validity_conditions", "REQUIRES_CONDITION", "validity_condition"),
        ("invalidity_conditions", "INVALID_WHEN", "invalidity_condition"),
    ]
    items = []
    for bucket_name, relation, condition_type in buckets:
        for entry in record.get(bucket_name, []):
            items.append((bucket_name, entry, relation))
    return items


def _build_traceability_payload(item: dict[str, Any], evidence_ids: list[str]) -> dict[str, Any]:
    trace = item["traceability"]
    return {
        "controller_decision_id": item["controller_decision_id"],
        "verification_result_id": item["verification_result_id"],
        "reviewed_proposal_id": item["proposal_id"],
        "original_builder_proposal_id": item["reviewed_proposal"]["original_proposal_id"],
        "source_builder_packet_id": trace.get("source_builder_packet_id"),
        "source_record_id": item["source_record_id"],
        "paper_id": trace.get("paper_id"),
        "source_file": trace.get("source_file"),
        "page": trace.get("page"),
        "section_id": trace.get("section_id"),
        "section_name": trace.get("section_name"),
        "chunk_id": trace.get("chunk_id"),
        "provenance": trace.get("provenance", {}),
        "evidence_ids": evidence_ids,
    }


def _make_node(
    *,
    node_type: NodeType,
    label: str,
    identity_parts: list[Any],
    attributes: dict[str, Any],
    source_record_ids: list[str],
    evidence_ids: list[str],
    provenance: dict[str, Any],
    verification_status: str,
    lifecycle_status: str,
    graph_version: str | None,
    created_at: str,
) -> GraphNode:
    return GraphNode(
        node_id=generate_graph_node_id(node_type=node_type, identity_parts=identity_parts),
        node_type=node_type,
        label=label,
        attributes=attributes,
        source_record_ids=source_record_ids,
        evidence_ids=evidence_ids,
        provenance=provenance,
        verification_status=verification_status,
        lifecycle_status=lifecycle_status,
        active=True,
        introduced_in_version=graph_version,
        created_at=created_at,
        created_by=GRAPH_ACTOR,
    )


def _make_edge(
    *,
    source_node_id: str,
    target_node_id: str,
    relation: RelationType,
    attributes: dict[str, Any],
    source_record_ids: list[str],
    evidence_ids: list[str],
    provenance: dict[str, Any],
    verification_status: str,
    graph_version: str | None,
    created_at: str,
) -> GraphEdge:
    return GraphEdge(
        edge_id=generate_graph_edge_id(
            source_node_id=source_node_id,
            target_node_id=target_node_id,
            relation=relation,
            source_record_ids=source_record_ids,
        ),
        source_node_id=source_node_id,
        target_node_id=target_node_id,
        relation=relation,
        attributes=attributes,
        source_record_ids=source_record_ids,
        evidence_ids=evidence_ids,
        provenance=provenance,
        verification_status=verification_status,
        active=True,
        introduced_in_version=graph_version,
        created_at=created_at,
        created_by=GRAPH_ACTOR,
    )


def map_record_to_graph_elements(item: dict[str, Any], *, graph_version: str | None) -> tuple[list[GraphNode], list[GraphEdge], dict[str, Any]]:
    record = item["record"]
    verification = item["verification_result"]
    reviewed = item["reviewed_proposal"]
    annotations = _annotation_map(reviewed)
    created_at = _now_timestamp()
    verification_status = verification.get("overall_status", record.get("verification_status", "unverified"))
    lifecycle_status = verification.get("recommended_lifecycle_status", "under_review")
    evidence_ids = sorted({entry["evidence_id"] for entry in record.get("evidence", []) if entry.get("evidence_id")})
    provenance = _build_traceability_payload(item, evidence_ids)
    nodes: list[GraphNode] = []
    edges: list[GraphEdge] = []
    traceability_index: dict[str, Any] = {}

    paper_node = _make_node(
        node_type=NodeType.PAPER,
        label=provenance["paper_id"],
        identity_parts=[provenance["paper_id"]],
        attributes={"paper_id": provenance["paper_id"], "source_file": provenance["source_file"]},
        source_record_ids=[record["record_id"]],
        evidence_ids=evidence_ids,
        provenance=provenance,
        verification_status=verification_status,
        lifecycle_status=lifecycle_status,
        graph_version=graph_version,
        created_at=created_at,
    )
    nodes.append(paper_node)

    section_label = provenance.get("section_name") or provenance.get("section_id") or f"page_{provenance.get('page')}"
    section_node = _make_node(
        node_type=NodeType.SECTION,
        label=section_label,
        identity_parts=[provenance["paper_id"], provenance.get("section_id"), provenance.get("page")],
        attributes={
            "paper_id": provenance["paper_id"],
            "section_id": provenance.get("section_id"),
            "section_name": provenance.get("section_name"),
            "page": provenance.get("page"),
        },
        source_record_ids=[record["record_id"]],
        evidence_ids=evidence_ids,
        provenance=provenance,
        verification_status=verification_status,
        lifecycle_status=lifecycle_status,
        graph_version=graph_version,
        created_at=created_at,
    )
    nodes.append(section_node)
    edges.append(
        _make_edge(
            source_node_id=section_node.node_id,
            target_node_id=paper_node.node_id,
            relation=RelationType.LOCATED_IN,
            attributes={},
            source_record_ids=[record["record_id"]],
            evidence_ids=evidence_ids,
            provenance=provenance,
            verification_status=verification_status,
            graph_version=graph_version,
            created_at=created_at,
        )
    )

    equation_node = _make_node(
        node_type=NodeType.EQUATION_MODEL,
        label=record.get("name", record["record_id"]),
        identity_parts=[record["record_id"]],
        attributes={
            "record_type": record.get("record_type"),
            "original_equation": record.get("original_equation"),
            "normalized_equation": record.get("normalized_equation"),
            "canonical_equation_key": record.get("canonical_equation_key"),
            "purpose": record.get("purpose"),
            "physical_meaning": record.get("physical_meaning"),
            "applicable_regimes": record.get("applicable_regimes", []),
            "limitations": record.get("limitations", []),
            "promotion_required_warnings": record.get("promotion_required_warnings", []),
            "approved_with_limitations": record.get("approved_with_limitations", False),
            "promotion_decision_id": record.get("promotion_decision_id"),
            "promotion_reviewer": record.get("promotion_reviewer"),
            "promotion_reviewer_role": record.get("promotion_reviewer_role"),
            "approval_packet_id": record.get("approval_packet_id"),
            "approval_decision_id": record.get("approval_decision_id"),
            "approval_decision": record.get("approval_decision"),
            "approval_reviewer_name": record.get("approval_reviewer_name"),
            "approval_reviewer_role": record.get("approval_reviewer_role"),
            "approval_decision_timestamp": record.get("approval_decision_timestamp"),
            "approval_explicit_confirmation": record.get("approval_explicit_confirmation"),
            "approved_applicability": record.get("approved_applicability", {}),
            "field_support_annotations": reviewed["original_proposal"]["proposed_payload"].get("field_support_annotations", []),
        },
        source_record_ids=[record["record_id"]],
        evidence_ids=evidence_ids,
        provenance=provenance,
        verification_status=verification_status,
        lifecycle_status=lifecycle_status,
        graph_version=graph_version,
        created_at=created_at,
    )
    nodes.append(equation_node)
    edges.append(
        _make_edge(
            source_node_id=equation_node.node_id,
            target_node_id=section_node.node_id,
            relation=RelationType.LOCATED_IN,
            attributes={},
            source_record_ids=[record["record_id"]],
            evidence_ids=evidence_ids,
            provenance=provenance,
            verification_status=verification_status,
            graph_version=graph_version,
            created_at=created_at,
        )
    )

    verification_node = _make_node(
        node_type=NodeType.VERIFICATION_RESULT,
        label=verification.get("recommended_lifecycle_status", "under_review"),
        identity_parts=[verification["verification_id"]],
        attributes={
            "verification_id": verification["verification_id"],
            "overall_status": verification.get("overall_status"),
            "recommended_lifecycle_status": verification.get("recommended_lifecycle_status"),
            "overall_summary": verification.get("overall_summary"),
            "missing_information": verification.get("missing_information", []),
            "requested_revisions": verification.get("requested_revisions", []),
        },
        source_record_ids=[record["record_id"]],
        evidence_ids=verification.get("evidence", []),
        provenance=provenance,
        verification_status=verification.get("overall_status", "unverified"),
        lifecycle_status=verification.get("recommended_lifecycle_status", "under_review"),
        graph_version=graph_version,
        created_at=created_at,
    )
    nodes.append(verification_node)
    edges.append(
        _make_edge(
            source_node_id=equation_node.node_id,
            target_node_id=verification_node.node_id,
            relation=RelationType.VERIFIED_BY,
            attributes={},
            source_record_ids=[record["record_id"]],
            evidence_ids=verification.get("evidence", []),
            provenance=provenance,
            verification_status=verification.get("overall_status", "unverified"),
            graph_version=graph_version,
            created_at=created_at,
        )
    )

    for evidence in record.get("evidence", []):
        evidence_node = _make_node(
            node_type=NodeType.EVIDENCE,
            label=evidence.get("evidence_text", "")[:80] or evidence["evidence_id"],
            identity_parts=[evidence["evidence_id"]],
            attributes={
                "evidence_text": evidence.get("evidence_text", ""),
                "evidence_type": evidence.get("evidence_type"),
                "evidence_strength": evidence.get("evidence_strength"),
                "direct_quotation": evidence.get("direct_quotation"),
                "paper_id": evidence.get("paper_id"),
                "page": evidence.get("page"),
                "section_id": evidence.get("section_id"),
                "chunk_id": evidence.get("chunk_id"),
            },
            source_record_ids=[record["record_id"]],
            evidence_ids=[evidence["evidence_id"]],
            provenance=provenance,
            verification_status=verification_status,
            lifecycle_status=lifecycle_status,
            graph_version=graph_version,
            created_at=created_at,
        )
        nodes.append(evidence_node)
        edges.append(
            _make_edge(
                source_node_id=evidence_node.node_id,
                target_node_id=section_node.node_id,
                relation=RelationType.LOCATED_IN,
                attributes={},
                source_record_ids=[record["record_id"]],
                evidence_ids=[evidence["evidence_id"]],
                provenance=provenance,
                verification_status=verification_status,
                graph_version=graph_version,
                created_at=created_at,
            )
        )
        edges.append(
            _make_edge(
                source_node_id=equation_node.node_id,
                target_node_id=evidence_node.node_id,
                relation=RelationType.DERIVED_FROM,
                attributes={},
                source_record_ids=[record["record_id"]],
                evidence_ids=[evidence["evidence_id"]],
                provenance=provenance,
                verification_status=verification_status,
                graph_version=graph_version,
                created_at=created_at,
            )
        )

    for bucket_name, items, relation, quantity_role in (
        ("inputs", record.get("inputs", []), RelationType.HAS_INPUT, "input"),
        ("variables", record.get("variables", []), RelationType.HAS_INPUT, "variable"),
        ("parameters", record.get("parameters", []), RelationType.HAS_INPUT, "parameter"),
        ("outputs", record.get("outputs", []), RelationType.HAS_OUTPUT, "output"),
    ):
        for entry in items:
            label = entry.get("name") or entry.get("symbol") or bucket_name
            node = _make_node(
                node_type=NodeType.QUANTITY,
                label=label,
                identity_parts=[record["record_id"], quantity_role, label, entry.get("symbol")],
                attributes={
                    "role": quantity_role,
                    "symbol": entry.get("symbol"),
                    "description": entry.get("description"),
                    "unit": entry.get("unit"),
                    "value": entry.get("value"),
                    "support_annotation": annotations.get(bucket_name),
                },
                source_record_ids=[record["record_id"]],
                evidence_ids=entry.get("source_evidence", []),
                provenance=provenance,
                verification_status=verification_status,
                lifecycle_status=lifecycle_status,
                graph_version=graph_version,
                created_at=created_at,
            )
            nodes.append(node)
            edges.append(
                _make_edge(
                    source_node_id=equation_node.node_id,
                    target_node_id=node.node_id,
                    relation=relation,
                    attributes={"quantity_role": quantity_role},
                    source_record_ids=[record["record_id"]],
                    evidence_ids=entry.get("source_evidence", []),
                    provenance=provenance,
                    verification_status=verification_status,
                    graph_version=graph_version,
                    created_at=created_at,
                )
            )

    for bucket_name, condition_entry, relation in _condition_iter(record):
        label = condition_entry.get("description", bucket_name)
        node = _make_node(
            node_type=NodeType.CONDITION,
            label=label,
            identity_parts=[record["record_id"], bucket_name, label],
            attributes={
                "condition_type": condition_entry.get("condition_type"),
                "structured_range": condition_entry.get("structured_range"),
                "directly_extracted": condition_entry.get("directly_extracted"),
                "support_annotation": annotations.get(bucket_name),
            },
            source_record_ids=[record["record_id"]],
            evidence_ids=condition_entry.get("evidence", []),
            provenance=provenance,
            verification_status=verification_status,
            lifecycle_status=lifecycle_status,
            graph_version=graph_version,
            created_at=created_at,
        )
        nodes.append(node)
        edges.append(
            _make_edge(
                source_node_id=equation_node.node_id,
                target_node_id=node.node_id,
                relation=RelationType(relation),
                attributes={"condition_bucket": bucket_name},
                source_record_ids=[record["record_id"]],
                evidence_ids=condition_entry.get("evidence", []),
                provenance=provenance,
                verification_status=verification_status,
                graph_version=graph_version,
                created_at=created_at,
            )
        )

    for material in record.get("applicable_materials", []):
        material_node = _make_node(
            node_type=NodeType.MATERIAL,
            label=material,
            identity_parts=[material],
            attributes={"normalized_identifier": _normalize(material), "support_annotation": annotations.get("applicable_materials")},
            source_record_ids=[record["record_id"]],
            evidence_ids=evidence_ids,
            provenance=provenance,
            verification_status=verification_status,
            lifecycle_status=lifecycle_status,
            graph_version=graph_version,
            created_at=created_at,
        )
        nodes.append(material_node)
        edges.append(
            _make_edge(
                source_node_id=equation_node.node_id,
                target_node_id=material_node.node_id,
                relation=RelationType.APPLIES_TO_MATERIAL,
                attributes={},
                source_record_ids=[record["record_id"]],
                evidence_ids=evidence_ids,
                provenance=provenance,
                verification_status=verification_status,
                graph_version=graph_version,
                created_at=created_at,
            )
        )

    if record.get("implementation_procedure"):
        procedure_node = _make_node(
            node_type=NodeType.IMPLEMENTATION_PROCEDURE,
            label=f"{record.get('name')} procedure",
            identity_parts=[record["record_id"], "implementation_procedure"],
            attributes={
                "steps": record.get("implementation_procedure", []),
                "support_annotation": annotations.get("implementation_procedure"),
            },
            source_record_ids=[record["record_id"]],
            evidence_ids=evidence_ids,
            provenance=provenance,
            verification_status=verification_status,
            lifecycle_status=lifecycle_status,
            graph_version=graph_version,
            created_at=created_at,
        )
        nodes.append(procedure_node)
        edges.append(
            _make_edge(
                source_node_id=equation_node.node_id,
                target_node_id=procedure_node.node_id,
                relation=RelationType.HAS_PROCEDURE,
                attributes={},
                source_record_ids=[record["record_id"]],
                evidence_ids=evidence_ids,
                provenance=provenance,
                verification_status=verification_status,
                graph_version=graph_version,
                created_at=created_at,
            )
        )

    for alternative in record.get("alternatives", []):
        if alternative.get("referenced_record_id"):
            edges.append(
                _make_edge(
                    source_node_id=equation_node.node_id,
                    target_node_id=generate_graph_node_id(node_type=NodeType.EQUATION_MODEL, identity_parts=[alternative["referenced_record_id"]]),
                    relation=RelationType.ALTERNATIVE_TO,
                    attributes={"comparison_note": alternative.get("comparison_note")},
                    source_record_ids=[record["record_id"]],
                    evidence_ids=alternative.get("evidence", []),
                    provenance=provenance,
                    verification_status=verification_status,
                    graph_version=graph_version,
                    created_at=created_at,
                )
            )

    for node in nodes:
        traceability_index[node.node_id] = deepcopy(provenance)
    for edge in edges:
        traceability_index[edge.edge_id] = deepcopy(provenance)
    return nodes, edges, traceability_index


def _validate_traceability(item: dict[str, Any]) -> list[str]:
    errors = []
    trace = item.get("traceability", {})
    decision = item.get("controller_decision", {})
    if not trace.get("paper_id") or not trace.get("source_file"):
        errors.append("broken traceability: missing paper_id or source_file")
    if decision.get("verification_result_id") and decision.get("verification_result_id") != item.get("verification_result_id"):
        errors.append("broken traceability: decision verification_result_id mismatch")
    if decision.get("reviewed_proposal_id") and decision.get("reviewed_proposal_id") != item.get("proposal_id"):
        errors.append("broken traceability: decision reviewed_proposal_id mismatch")
    return errors


def _build_pending_or_rejected(item: dict[str, Any], *, created_at: str) -> tuple[PendingItem | None, RejectedItem | None]:
    decision = item["controller_decision"]
    action = decision.get("action", "INVALID")
    reason = decision.get("reasoning_summary", "")
    if action in {"REQUEST_REVISION", "HOLD_FOR_MORE_EVIDENCE"}:
        pending = PendingItem(
            item_id=f"pending_{_stable_hash([item['controller_decision_id'], action])}",
            decision_action=action,
            reason=reason,
            required_evidence=list(item.get("evidence_references", [])),
            requested_revisions=list(decision.get("requested_revisions", [])),
            builder_proposal_id=item["reviewed_proposal"]["original_proposal_id"],
            verifier_result_id=item["verification_result_id"],
            controller_decision_id=item["controller_decision_id"],
            source_record_id=item["source_record_id"],
            source_provenance=item.get("traceability", {}).get("provenance", {}),
            last_reviewed_timestamp=created_at,
        )
        return pending, None
    if action == "REJECT" or action == "INVALID":
        rejected = RejectedItem(
            item_id=f"rejected_{_stable_hash([item['controller_decision_id'], action])}",
            decision_action=action,
            reason=reason or "Malformed or ineligible decision.",
            builder_proposal_id=item["reviewed_proposal"]["original_proposal_id"],
            verifier_result_id=item["verification_result_id"],
            controller_decision_id=item["controller_decision_id"],
            source_record_id=item["source_record_id"],
            source_provenance=item.get("traceability", {}).get("provenance", {}),
            evidence_references=list(item.get("evidence_references", [])),
            last_reviewed_timestamp=created_at,
        )
        return None, rejected
    return None, None


def build_change_plan_for_input(
    item: dict[str, Any],
    *,
    base_snapshot: GraphSnapshot,
    base_graph_version: str | None = None,
    planned_graph_version: str | None = None,
    created_at_override: str | None = None,
) -> GraphChangePlan:
    created_at = created_at_override or _now_timestamp()
    decision = item["controller_decision"]
    reviewed = item["reviewed_proposal"]
    operation = reviewed["original_proposal"].get("operation", "ADD_RECORD")
    materialization_authority = item.get("materialization_authority")
    plan = GraphChangePlan(
        change_plan_id=generate_change_plan_id(
            base_graph_version=base_graph_version or base_snapshot.graph_version,
            controller_decision_id=item["controller_decision_id"],
            operation=operation,
            source_record_id=item["source_record_id"],
        ),
        base_graph_version=base_graph_version or base_snapshot.graph_version,
        controller_decision_id=item["controller_decision_id"],
        proposal_id=item["proposal_id"],
        source_record_id=item["source_record_id"],
        operation=operation,
        traceability=deepcopy(item.get("traceability", {})),
        created_at=created_at,
    )

    if materialization_authority not in {"HUMAN_APPROVAL", "SYNTHETIC_HUMAN_APPROVAL"}:
        plan.validation_warnings.append("controller recommendations cannot materialize knowledge without explicit human approval")
        return plan

    if decision.get("action") != "ACCEPT":
        plan.validation_warnings.append(f"materialization blocked because controller action is {decision.get('action')}")
        return plan

    traceability_errors = _validate_traceability(item)
    if traceability_errors:
        plan.conflicts.extend(traceability_errors)
        return plan

    if base_graph_version is not None and base_graph_version != base_snapshot.graph_version:
        plan.conflicts.append("stale base graph version conflict detected")
        return plan

    if operation == "DEPRECATE_RECORD":
        matched_nodes = [node.node_id for node in base_snapshot.nodes if item["source_record_id"] in node.source_record_ids and node.active]
        matched_edges = [edge.edge_id for edge in base_snapshot.edges if item["source_record_id"] in edge.source_record_ids and edge.active]
        if not matched_nodes and not matched_edges:
            plan.conflicts.append("no active graph elements found for DEPRECATE_RECORD")
            return plan
        plan.nodes_to_deprecate.extend(matched_nodes)
        plan.edges_to_deprecate.extend(matched_edges)
        plan.eligible_for_apply = True
        plan.validation_warnings.extend(validate_change_plan_document(model_to_dict(plan)))
        return plan

    nodes, edges, _traceability_index = map_record_to_graph_elements(item, graph_version=planned_graph_version)
    existing_nodes = {node.node_id: model_to_dict(node) for node in base_snapshot.nodes}
    existing_edges = {edge.edge_id: model_to_dict(edge) for edge in base_snapshot.edges}
    existing_equation_nodes = [model_to_dict(node) for node in base_snapshot.nodes if node.node_type.value == "EquationModel"]
    potential_duplicates = find_potential_duplicate_signals(item["record"], existing_equation_nodes)
    plan.duplicate_candidates.extend(potential_duplicates)

    for node in nodes:
        document = model_to_dict(node)
        plan.validation_warnings.extend(validate_graph_node_document(document))
        if node.node_id in existing_nodes:
            if detect_exact_node_duplicate(existing_nodes, document):
                plan.validation_warnings.append(f"suppressed exact duplicate node {node.node_id}")
            elif existing_nodes[node.node_id].get("node_type") != document.get("node_type") or existing_nodes[node.node_id].get("label") != document.get("label"):
                plan.conflicts.append(f"same stable node ID with different immutable identity data: {node.node_id}")
            else:
                plan.nodes_to_update.append(document)
        else:
            plan.nodes_to_add.append(document)
    for edge in edges:
        document = model_to_dict(edge)
        plan.validation_warnings.extend(validate_graph_edge_document(document))
        if edge.edge_id in existing_edges:
            if detect_exact_edge_duplicate(existing_edges, document):
                plan.validation_warnings.append(f"suppressed exact duplicate edge {edge.edge_id}")
            elif existing_edges[edge.edge_id].get("provenance") != document.get("provenance"):
                plan.conflicts.append(f"duplicate active edge with inconsistent provenance: {edge.edge_id}")
            else:
                plan.edges_to_update.append(document)
        else:
            plan.edges_to_add.append(document)

    planned_changes = bool(
        plan.nodes_to_add
        or plan.nodes_to_update
        or plan.nodes_to_deprecate
        or plan.edges_to_add
        or plan.edges_to_update
        or plan.edges_to_deprecate
    )
    if not planned_changes and not plan.conflicts:
        plan.validation_warnings.append("no-op exact duplicate application suppressed")
    plan.eligible_for_apply = planned_changes and not bool(plan.conflicts)
    plan.validation_warnings.extend(validate_change_plan_document(model_to_dict(plan)))
    return plan


def _rebuild_traceability_index(snapshot: GraphSnapshot) -> None:
    index: dict[str, Any] = {}
    for node in snapshot.nodes:
        index[node.node_id] = deepcopy(node.provenance)
    for edge in snapshot.edges:
        index[edge.edge_id] = deepcopy(edge.provenance)
    snapshot.traceability_index = index


def _apply_change_plan(snapshot: GraphSnapshot, plan: GraphChangePlan, *, graph_version: str) -> GraphSnapshot:
    updated = deepcopy(snapshot)
    node_index = {node.node_id: node for node in updated.nodes}
    edge_index = {edge.edge_id: edge for edge in updated.edges}
    for item in plan.nodes_to_add:
        if item["node_id"] in node_index:
            continue
        node_index[item["node_id"]] = GraphNode(
            node_id=item["node_id"],
            node_type=NodeType(item["node_type"]),
            label=item["label"],
            attributes=item.get("attributes", {}),
            source_record_ids=item.get("source_record_ids", []),
            evidence_ids=item.get("evidence_ids", []),
            provenance=item.get("provenance", {}),
            verification_status=item.get("verification_status", "unverified"),
            lifecycle_status=item.get("lifecycle_status", "proposed"),
            active=item.get("active", True),
            schema_version=item.get("schema_version", ""),
            introduced_in_version=item.get("introduced_in_version"),
            deprecated_in_version=item.get("deprecated_in_version"),
            created_at=item.get("created_at", ""),
            created_by=item.get("created_by", ""),
        )
    for item in plan.nodes_to_update:
        if item["node_id"] in node_index:
            node = node_index[item["node_id"]]
            node.attributes = item.get("attributes", {})
            node.evidence_ids = item.get("evidence_ids", [])
            node.provenance = item.get("provenance", {})
    for node_id in plan.nodes_to_deprecate:
        if node_id in node_index:
            node_index[node_id].active = False
            node_index[node_id].deprecated_in_version = graph_version
    for item in plan.edges_to_add:
        if item["edge_id"] in edge_index:
            continue
        edge_index[item["edge_id"]] = GraphEdge(
            edge_id=item["edge_id"],
            source_node_id=item["source_node_id"],
            target_node_id=item["target_node_id"],
            relation=RelationType(item["relation"]),
            attributes=item.get("attributes", {}),
            source_record_ids=item.get("source_record_ids", []),
            evidence_ids=item.get("evidence_ids", []),
            provenance=item.get("provenance", {}),
            verification_status=item.get("verification_status", "unverified"),
            active=item.get("active", True),
            schema_version=item.get("schema_version", ""),
            introduced_in_version=item.get("introduced_in_version"),
            deprecated_in_version=item.get("deprecated_in_version"),
            created_at=item.get("created_at", ""),
            created_by=item.get("created_by", ""),
        )
    for item in plan.edges_to_update:
        if item["edge_id"] in edge_index:
            edge = edge_index[item["edge_id"]]
            edge.attributes = item.get("attributes", {})
            edge.evidence_ids = item.get("evidence_ids", [])
            edge.provenance = item.get("provenance", {})
    for edge_id in plan.edges_to_deprecate:
        if edge_id in edge_index:
            edge_index[edge_id].active = False
            edge_index[edge_id].deprecated_in_version = graph_version
    updated.nodes = list(node_index.values())
    updated.edges = list(edge_index.values())
    updated.applied_change_plan_ids = updated.applied_change_plan_ids + [plan.change_plan_id]
    _rebuild_traceability_index(updated)
    return updated


def _build_pending_and_rejected(inputs: list[dict[str, Any]]) -> tuple[list[PendingItem], list[RejectedItem]]:
    pending: list[PendingItem] = []
    rejected: list[RejectedItem] = []
    created_at = _now_timestamp()
    for item in inputs:
        pending_item, rejected_item = _build_pending_or_rejected(item, created_at=created_at)
        if pending_item:
            pending.append(pending_item)
        if rejected_item:
            rejected.append(rejected_item)
    return pending, rejected


def _write_pending_and_rejected(output_root: Path, pending_items: list[PendingItem], rejected_items: list[RejectedItem]) -> None:
    pending_dir = output_root / "pending"
    rejected_dir = output_root / "rejected"
    pending_dir.mkdir(parents=True, exist_ok=True)
    rejected_dir.mkdir(parents=True, exist_ok=True)
    write_json_file(pending_items, pending_dir / "pending_items.json")
    write_json_file(rejected_items, rejected_dir / "rejected_items.json")
    for item in pending_items:
        write_json_file(item, pending_dir / f"{item.item_id}.json")
    for item in rejected_items:
        write_json_file(item, rejected_dir / f"{item.item_id}.json")


def _write_change_plans(output_root: Path, change_plans: list[GraphChangePlan], run_label: str) -> None:
    change_plan_dir = output_root / "change_plans"
    change_plan_dir.mkdir(parents=True, exist_ok=True)
    for plan in change_plans:
        write_json_file(plan, change_plan_dir / f"{run_label}_{plan.change_plan_id}.json")


def _persist_snapshot(output_root: Path, snapshot: GraphSnapshot, pending_items: list[PendingItem], rejected_items: list[RejectedItem]) -> tuple[list[str], str]:
    graph_version = snapshot.graph_version or next_graph_version(output_root=output_root)
    snapshot.graph_version = graph_version
    snapshot_checksum = compute_snapshot_checksum(snapshot)
    manifest = GraphVersionManifest(
        graph_version=graph_version,
        parent_version=snapshot.parent_version,
        snapshot_id=snapshot.snapshot_id,
        applied_change_plan_ids=list(snapshot.applied_change_plan_ids),
        node_count=len(snapshot.nodes),
        edge_count=len(snapshot.edges),
        active_node_count=sum(1 for item in snapshot.nodes if item.active),
        active_edge_count=sum(1 for item in snapshot.edges if item.active),
        pending_count=len(pending_items),
        rejected_count=len(rejected_items),
        created_at=snapshot.created_at,
        created_by=snapshot.created_by,
        content_checksum=snapshot_checksum,
    )
    current_dir = output_root / "current"
    current_dir.mkdir(parents=True, exist_ok=True)
    snapshot_path = write_graph_snapshot(snapshot, current_dir / "snapshot.json")
    export_graph_csv(snapshot, current_dir)
    export_graph_graphml(snapshot, current_dir)
    write_json_file(manifest, current_dir / "manifest.json")
    version_dir = write_snapshot_bundle(
        output_root=output_root,
        snapshot=snapshot,
        manifest=manifest,
        additional_files={
            "graph_nodes.csv": current_dir / "graph_nodes.csv",
            "graph_edges.csv": current_dir / "graph_edges.csv",
            "graph.graphml": current_dir / "graph.graphml",
        },
    )
    reloaded_checksum = compute_snapshot_checksum(load_graph_snapshot(version_dir / "snapshot.json"))
    return [graph_version], "valid" if reloaded_checksum == snapshot_checksum else "invalid"


def _run_pass(
    *,
    input_items: list[dict[str, Any]],
    output_root: Path,
    run_label: str,
    mode: str,
) -> dict[str, Any]:
    pending_items, rejected_items = _build_pending_and_rejected(input_items)
    _write_pending_and_rejected(output_root, pending_items, rejected_items)
    base_snapshot = _load_current_snapshot(output_root)
    planned_version = next_graph_version(output_root=output_root) if mode == APPLY_MODE else None
    change_plans = [
        build_change_plan_for_input(item, base_snapshot=base_snapshot, planned_graph_version=planned_version)
        for item in input_items
    ]
    _write_change_plans(output_root, change_plans, run_label)

    graph_versions_created: list[str] = []
    materialized_snapshot_dict: dict[str, Any] | None = None
    idempotency_result = "not_applied"
    snapshot_checksum_result = "not_applicable"
    if mode == APPLY_MODE:
        working_snapshot = deepcopy(base_snapshot)
        working_snapshot.parent_version = base_snapshot.graph_version
        working_snapshot.graph_version = planned_version
        working_snapshot.snapshot_id = f"{planned_version}_snapshot"
        working_snapshot.created_at = _now_timestamp()
        working_snapshot.created_by = GRAPH_ACTOR
        eligible_plans = [plan for plan in change_plans if plan.eligible_for_apply]
        if eligible_plans:
            before_node_count = len(working_snapshot.nodes)
            before_edge_count = len(working_snapshot.edges)
            for plan in eligible_plans:
                working_snapshot = _apply_change_plan(working_snapshot, plan, graph_version=planned_version or "")
            integrity_errors = validate_snapshot_integrity(working_snapshot)
            if integrity_errors:
                snapshot_checksum_result = "invalid"
            else:
                graph_versions_created, snapshot_checksum_result = _persist_snapshot(output_root, working_snapshot, pending_items, rejected_items)
                materialized_snapshot_dict = model_to_dict(working_snapshot)
                idempotency_result = "applied_noop" if (len(working_snapshot.nodes) == before_node_count and len(working_snapshot.edges) == before_edge_count) else "applied_changes"
        else:
            idempotency_result = "no_eligible_changes"
    summary = summarize_materialization_run(
        input_items=input_items,
        change_plans=[model_to_dict(plan) for plan in change_plans],
        pending_items=[model_to_dict(item) for item in pending_items],
        rejected_items=[model_to_dict(item) for item in rejected_items],
        materialized_snapshot=materialized_snapshot_dict,
        graph_versions_created=graph_versions_created,
        idempotency_result=idempotency_result,
        snapshot_checksum_result=snapshot_checksum_result,
        run_label=run_label,
    )
    diagnostics_dir = output_root / "diagnostics"
    reports_dir = output_root / "review_reports"
    diagnostics_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)
    write_json_file(summary, diagnostics_dir / f"{run_label}_summary.json")
    (diagnostics_dir / f"{run_label}_summary.md").write_text(build_diagnostics_markdown(summary), encoding="utf-8")
    (reports_dir / f"{run_label}_review_report.md").write_text(
        build_review_report_markdown(input_items=input_items, change_plans=[model_to_dict(plan) for plan in change_plans], run_label=run_label),
        encoding="utf-8",
    )
    return summary


def run_engineering_graph_materialization(
    *,
    mode: str = DEFAULT_MODE,
    output_root: Path | None = None,
    input_items: list[dict[str, Any]] | None = None,
    run_label: str = REAL_RUN_LABEL,
) -> dict[str, Any]:
    if mode not in {DEFAULT_MODE, APPLY_MODE}:
        raise ValueError(f"Unknown materialization mode {mode!r}")
    root = output_root or GRAPH_OUTPUT_ROOT
    for directory in ("change_plans", "snapshots", "current", "pending", "rejected", "diagnostics", "review_reports"):
        (root / directory).mkdir(parents=True, exist_ok=True)
    items = input_items if input_items is not None else _load_real_inputs()
    return _run_pass(input_items=items, output_root=root, run_label=run_label, mode=mode)


def run_phase3a5_evaluation_suite(output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or GRAPH_OUTPUT_ROOT
    real_summary = run_engineering_graph_materialization(output_root=root, mode=DEFAULT_MODE, run_label=REAL_RUN_LABEL)
    synthetic_root = root / "_synthetic_workspace"
    synthetic_summary = run_engineering_graph_materialization(
        output_root=synthetic_root,
        mode=DEFAULT_MODE,
        input_items=build_synthetic_inputs(),
        run_label=SYNTHETIC_RUN_LABEL,
    )
    diagnostics_dir = root / "diagnostics"
    reports_dir = root / "review_reports"
    diagnostics_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)
    write_json_file(synthetic_summary, diagnostics_dir / f"{SYNTHETIC_RUN_LABEL}_summary.json")
    (diagnostics_dir / f"{SYNTHETIC_RUN_LABEL}_summary.md").write_text(build_diagnostics_markdown(synthetic_summary), encoding="utf-8")
    source_report = synthetic_root / "review_reports" / f"{SYNTHETIC_RUN_LABEL}_review_report.md"
    if source_report.exists():
        (reports_dir / f"{SYNTHETIC_RUN_LABEL}_review_report.md").write_text(source_report.read_text(encoding="utf-8"), encoding="utf-8")
    return {"real": real_summary, "synthetic": synthetic_summary}


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Phase 3A5 engineering graph materialization.")
    parser.add_argument("--mode", default=DEFAULT_MODE, choices=[DEFAULT_MODE, APPLY_MODE])
    parser.add_argument("--synthetic", action="store_true", help="Run synthetic evaluation inputs instead of real controller outputs.")
    parser.add_argument("--output-root", type=Path, default=GRAPH_OUTPUT_ROOT)
    args = parser.parse_args()
    summary = run_engineering_graph_materialization(
        mode=args.mode,
        output_root=args.output_root,
        input_items=build_synthetic_inputs() if args.synthetic else None,
        run_label=SYNTHETIC_RUN_LABEL if args.synthetic else REAL_RUN_LABEL,
    )
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
