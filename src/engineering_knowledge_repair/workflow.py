"""End-to-end evidence repair workflow for Phase 3B5."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from .approval_template import build_blank_approval_template
from .constants import OUTPUT_ROOT, TARGET_CANDIDATES
from .diagnostics import build_diagnostics
from .repair import build_readiness_assessment, build_repair_packet, build_repaired_record
from .review_packet import build_review_packet
from .serialization import load_json_document, model_to_dict, write_json_document, write_markdown
from .source_loader import load_candidate_bundle
from .validation import validate_human_approval_template


PROTECTED_PATHS = [
    Path("outputs/retrieval/how_is_recoil_pressure_modeled_top5.json"),
    Path("outputs/answers/how_is_recoil_pressure_modeled_answer.json"),
    Path("outputs/engineering_knowledge_promotion/review_packets/proposal_4a55d1e7f01b.json"),
]


def _checksum(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_review_report(output_root: Path, review_packets: list[dict[str, Any]], readiness_items: list[dict[str, Any]]) -> Path:
    lines = ["# Phase 3B5 Review Report", ""]
    for review_packet, readiness in zip(review_packets, readiness_items, strict=True):
        lines.append(f"## {review_packet['candidate_name']}")
        lines.append(f"- Candidate record ID: `{review_packet['candidate_record_id']}`")
        lines.append(f"- Readiness outcome: `{readiness['readiness_outcome']}`")
        lines.append(f"- Review packet: `outputs/engineering_knowledge_repair/review_packets/{review_packet['candidate_record_id']}.md`")
        lines.append("")
    path = output_root / "review_reports" / "review_report.md"
    return write_markdown("\n".join(lines), path)


def run_evidence_repair_workflow(output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or OUTPUT_ROOT
    before_checksums = {path.as_posix(): _checksum(path) for path in PROTECTED_PATHS if path.exists()}
    repair_packets = []
    repaired_records = []
    readiness_items = []
    review_packets = []
    approval_templates = []
    for candidate_key in TARGET_CANDIDATES:
        bundle = load_candidate_bundle(candidate_key)
        repair_packet = build_repair_packet(bundle)
        repaired = build_repaired_record(bundle, repair_packet)
        readiness = build_readiness_assessment(bundle, repaired)
        review_packet = build_review_packet(model_to_dict(repair_packet), model_to_dict(repaired), model_to_dict(readiness))
        approval_template = build_blank_approval_template(repair_packet.candidate_record_id)
        validate_human_approval_template(model_to_dict(approval_template))

        repair_packets.append(model_to_dict(repair_packet))
        repaired_records.append(model_to_dict(repaired))
        readiness_items.append(model_to_dict(readiness))
        review_packets.append(model_to_dict(review_packet))
        approval_templates.append(model_to_dict(approval_template))

    diagnostics = build_diagnostics(repaired_records, readiness_items)
    for document in repair_packets:
        write_json_document(document, root / "packets" / f"{document['candidate_record_id']}.json")
    for document in repaired_records:
        write_json_document(document, root / "repaired_records" / f"{document['source_record_id']}.json")
    for document in readiness_items:
        write_json_document(document, root / "readiness" / f"{document['candidate_record_id']}.json")
    for document in review_packets:
        write_json_document(document, root / "review_packets" / f"{document['candidate_record_id']}.json")
        write_markdown(document["markdown"], root / "review_packets" / f"{document['candidate_record_id']}.md")
    for document in approval_templates:
        write_json_document(document, root / "approval_templates" / f"{document['candidate_record_id']}.json")
    write_json_document(diagnostics, root / "diagnostics" / "diagnostics.json")
    _write_review_report(root, review_packets, readiness_items)
    after_checksums = {path.as_posix(): _checksum(path) for path in PROTECTED_PATHS if path.exists()}
    result = {
        "candidates_processed": len(repair_packets),
        "repair_packets": [item["candidate_record_id"] for item in repair_packets],
        "review_packets": [f"outputs/engineering_knowledge_repair/review_packets/{item['candidate_record_id']}.md" for item in review_packets],
        "approval_templates": [f"outputs/engineering_knowledge_repair/approval_templates/{item['candidate_record_id']}.json" for item in approval_templates],
        "diagnostics": diagnostics,
        "protected_checksums_before": before_checksums,
        "protected_checksums_after": after_checksums,
        "protected_files_unchanged": before_checksums == after_checksums,
        "authoritative": False,
        "graph_version_created": None,
        "approved_or_promoted_records": [],
    }
    write_json_document(result, root / "diagnostics" / "repair_result.json")
    return result
