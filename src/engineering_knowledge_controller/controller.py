"""Offline orchestration for the Phase 3A4 controller prototype."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from src.engineering_knowledge import model_to_dict, write_json_file

from .constants import CONTROLLER_OUTPUT_ROOT, PROJECT_ROOT
from .diagnostics import build_controller_diagnostics_markdown, build_recommendation_report_markdown, summarize_controller_run
from .input_packets import build_controller_packets, inspect_phase3a3_outputs, validate_controller_input_packet_document
from .output_models import ProposalTraceabilityRecord
from .rules import evaluate_controller_packet


def run_offline_controller_pilot(output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or CONTROLLER_OUTPUT_ROOT
    packets_dir = root / "packets"
    decisions_dir = root / "decisions"
    reports_dir = root / "recommendation_reports"
    diagnostics_dir = root / "diagnostics"
    traceability_dir = root / "traceability"
    for directory in (packets_dir, decisions_dir, reports_dir, diagnostics_dir, traceability_dir):
        directory.mkdir(parents=True, exist_ok=True)
        for existing in directory.glob("*"):
            if existing.is_file():
                existing.unlink()

    inspection = inspect_phase3a3_outputs()
    packets = [model_to_dict(packet) for packet in build_controller_packets()]
    decisions: list[dict[str, Any]] = []
    traceability_records: list[dict[str, Any]] = []
    invalid_packets: list[dict[str, Any]] = []
    for packet in packets:
        write_json_file(packet, packets_dir / f"{packet['controller_packet_id']}.json")
        errors = validate_controller_input_packet_document(packet)
        if errors:
            invalid_packets.append({"controller_packet_id": packet["controller_packet_id"], "errors": errors})
            continue
        decision = model_to_dict(evaluate_controller_packet(packet))
        decisions.append(decision)
        write_json_file(decision, decisions_dir / f"{decision['decision_id']}.json")
        traceability_records.append(
            model_to_dict(
                ProposalTraceabilityRecord(
                    controller_packet_id=packet["controller_packet_id"],
                    decision_id=decision["decision_id"],
                    reviewed_proposal_id=packet["reviewed_proposal_id"],
                    original_builder_proposal_id=packet["original_builder_proposal_id"],
                    verification_result_id=packet["verification_result_id"],
                    subject_record_id=packet["subject_record_id"],
                    paper_id=packet["traceability"]["paper_id"],
                    source_file=packet["traceability"].get("source_file"),
                    page=packet["traceability"].get("page"),
                    section_id=packet["traceability"].get("section_id"),
                    section_name=packet["traceability"].get("section_name"),
                    chunk_id=packet["traceability"].get("chunk_id"),
                    evidence_references=list(packet.get("evidence_references", [])),
                    authoritative=False,
                )
            )
        )
    for item in traceability_records:
        write_json_file(item, traceability_dir / f"{item['decision_id']}.json")

    summary = summarize_controller_run(packets, decisions)
    summary["input_source_selection"] = inspection
    summary["invalid_packets"] = invalid_packets
    write_json_file(summary, diagnostics_dir / "summary.json")
    (diagnostics_dir / "summary.md").write_text(build_controller_diagnostics_markdown(summary), encoding="utf-8")
    (reports_dir / "controller_recommendation_report.md").write_text(
        build_recommendation_report_markdown(packets, decisions),
        encoding="utf-8",
    )
    write_json_file(traceability_records, diagnostics_dir / "traceability_index.json")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the offline Phase 3A4 controller pilot.")
    parser.add_argument("--output-root", type=Path, default=CONTROLLER_OUTPUT_ROOT)
    args = parser.parse_args()
    summary = run_offline_controller_pilot(output_root=args.output_root)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
