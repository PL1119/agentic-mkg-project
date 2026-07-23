"""Load and join real Builder, Verifier, Controller, and graph-pending artifacts."""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any

from src.engineering_knowledge.serialization import load_json_file

from .constants import BUILDER_OUTPUT_ROOT, CONTROLLER_OUTPUT_ROOT, GRAPH_OUTPUT_ROOT, VERIFIER_OUTPUT_ROOT


def _load_dir(root: Path) -> list[dict[str, Any]]:
    return [load_json_file(path) for path in sorted(root.glob("*.json"))]


def _index(items: list[dict[str, Any]], key: str) -> dict[str, dict[str, Any]]:
    result = {}
    for item in items:
        if item.get(key):
            result[item[key]] = item
    return result


def _load_pending_lookup(graph_output_root: Path) -> dict[str, dict[str, Any]]:
    pending_root = graph_output_root / "pending"
    pending_items = []
    payload_path = pending_root / "pending_items.json"
    if payload_path.exists():
        payload = load_json_file(payload_path)
        if isinstance(payload, list):
            pending_items.extend(payload)
    return {
        item.get("source_record_id") or item.get("controller_decision_id") or item.get("builder_proposal_id"): item
        for item in pending_items
    }


def load_real_proposal_bundles(
    *,
    builder_output_root: Path = BUILDER_OUTPUT_ROOT,
    verifier_output_root: Path = VERIFIER_OUTPUT_ROOT,
    controller_output_root: Path = CONTROLLER_OUTPUT_ROOT,
    graph_output_root: Path = GRAPH_OUTPUT_ROOT,
) -> list[dict[str, Any]]:
    builder_packets = _index(_load_dir(builder_output_root / "packets"), "packet_id")
    builder_proposals = _index(_load_dir(builder_output_root / "update_proposals"), "proposal_id")
    validated_records = _index(_load_dir(builder_output_root / "validated_records"), "record_id")

    reviewed_proposals = _index(_load_dir(verifier_output_root / "reviewed_proposals"), "proposal_id")
    verification_results = _index(_load_dir(verifier_output_root / "verification_results"), "verification_id")

    controller_packets = _index(_load_dir(controller_output_root / "packets"), "controller_packet_id")
    controller_decisions = _index(_load_dir(controller_output_root / "decisions"), "controller_packet_id")
    controller_traceability = _index(_load_dir(controller_output_root / "traceability"), "controller_packet_id")
    pending_lookup = _load_pending_lookup(graph_output_root)

    bundles: list[dict[str, Any]] = []
    for controller_packet_id, controller_packet in sorted(controller_packets.items()):
        reviewed = deepcopy(controller_packet["reviewed_proposal"])
        verification = deepcopy(controller_packet["verification_result"])
        builder_proposal = deepcopy(builder_proposals[controller_packet["original_builder_proposal_id"]])
        record = deepcopy(reviewed["original_proposal"]["proposed_payload"]["record"])
        builder_packet = deepcopy(builder_packets[controller_packet["source_builder_packet_id"]])
        controller_decision = deepcopy(controller_decisions[controller_packet_id])
        traceability = deepcopy(controller_traceability.get(controller_packet_id, {}))
        pending_item = deepcopy(
            pending_lookup.get(controller_packet["subject_record_id"])
            or pending_lookup.get(controller_decision.get("decision_id"))
            or {}
        )
        bundles.append(
            {
                "proposal_id": reviewed["original_proposal_id"],
                "reviewed_proposal_id": reviewed["proposal_id"],
                "record_id": record["record_id"],
                "controller_packet_id": controller_packet_id,
                "controller_decision_id": controller_decision.get("decision_id", ""),
                "verification_result_id": verification["verification_id"],
                "source_builder_packet_id": controller_packet["source_builder_packet_id"],
                "builder_packet": builder_packet,
                "builder_proposal": builder_proposal,
                "validated_record": deepcopy(validated_records.get(record["record_id"], record)),
                "reviewed_proposal": reviewed,
                "verification_result": verification,
                "controller_packet": controller_packet,
                "controller_decision": controller_decision,
                "controller_traceability": traceability,
                "pending_item": pending_item,
                "record": record,
                "materialization_input": {
                    "controller_packet_id": controller_packet_id,
                    "controller_packet": deepcopy(controller_packet),
                    "controller_decision_id": controller_decision.get("decision_id", ""),
                    "controller_decision": deepcopy(controller_decision),
                    "traceability": deepcopy(controller_packet.get("traceability", {})) | deepcopy(traceability),
                    "reviewed_proposal": reviewed,
                    "verification_result": verification,
                    "record": deepcopy(record),
                    "proposal_id": reviewed["proposal_id"],
                    "source_record_id": record["record_id"],
                    "verification_result_id": verification["verification_id"],
                    "paper_id": controller_packet["traceability"].get("paper_id", ""),
                    "page": controller_packet["traceability"].get("page"),
                    "record_name": record.get("name", ""),
                    "evidence_references": deepcopy(controller_packet.get("evidence_references", [])),
                },
            }
        )
    return bundles


def load_explicit_promotion_decisions(decisions_root: Path) -> list[dict[str, Any]]:
    if not decisions_root.exists():
        return []
    return [load_json_file(path) for path in sorted(decisions_root.glob("*.json"))]
