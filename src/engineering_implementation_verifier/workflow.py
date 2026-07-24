"""Offline Phase 3C2 workflow."""

from __future__ import annotations

import json
from pathlib import Path

from src.engineering_knowledge import model_to_dict

from .constants import OUTPUT_ROOT, REAL_RUN_LABEL, SYNTHETIC_RUN_LABEL
from .diagnostics import build_diagnostics_markdown, compare_checksum_snapshots, snapshot_protected_checksums, summarize_results
from .input_packets import build_verification_packet_from_paths
from .prompt_builder import build_task_prompt, load_system_prompt
from .revision_requests import build_revision_request
from .serialization import write_verification_document
from .validation import validate_revision_request, validate_verification_packet, validate_verification_result
from .verifier import build_verification_result, render_verification_markdown


def _proposal_paths(run_label: str) -> list[Path]:
    base = OUTPUT_ROOT.parents[0] / "engineering_implementer"
    subdir = "real_evaluation" if run_label == REAL_RUN_LABEL else "synthetic_evaluation"
    return sorted((base / subdir / "proposals").glob("*_proposal.json"))


def run_phase3c2_verification_pilot(output_root: Path | None = None) -> dict:
    root = output_root or OUTPUT_ROOT
    before_checksums = snapshot_protected_checksums()
    summaries = {}
    for run_label, output_subdir in (
        (REAL_RUN_LABEL, root / "real_evaluation"),
        (SYNTHETIC_RUN_LABEL, root / "synthetic_evaluation"),
    ):
        for directory in ("packets", "raw_outputs", "verification_results", "revision_requests", "review_reports", "prompts"):
            (output_subdir / directory).mkdir(parents=True, exist_ok=True)
        results = []
        revision_requests = []
        for proposal_path in _proposal_paths(run_label):
            packet = build_verification_packet_from_paths(proposal_path)
            packet_errors = validate_verification_packet(packet)
            if packet_errors:
                raise ValueError("Invalid verification packet:\n- " + "\n- ".join(packet_errors))
            result = build_verification_result(packet)
            result_errors = validate_verification_result(result)
            if result_errors:
                raise ValueError("Invalid verification result:\n- " + "\n- ".join(result_errors))
            raw_output = json.dumps(result, indent=2, ensure_ascii=True)
            revision_request = None
            if result["overall_status"] in {
                "REVISION_REQUIRED",
                "INVALID_PROPOSAL",
                "NOT_SUITABLE",
                "CONTRADICTED",
            }:
                revision_request = build_revision_request(result)
                revision_errors = validate_revision_request(revision_request)
                if revision_errors:
                    raise ValueError("Invalid revision request:\n- " + "\n- ".join(revision_errors))
                revision_requests.append(revision_request)
            base_name = proposal_path.stem.removesuffix("_proposal")
            write_verification_document(packet, output_subdir / "packets" / f"{base_name}_packet.json")
            (output_subdir / "raw_outputs" / f"{base_name}_raw_output.json").write_text(raw_output + "\n", encoding="utf-8")
            write_verification_document(result, output_subdir / "verification_results" / f"{base_name}_verification.json")
            (output_subdir / "review_reports" / f"{base_name}_verification.md").write_text(render_verification_markdown(result), encoding="utf-8")
            (output_subdir / "prompts" / f"{base_name}_system_prompt.md").write_text(load_system_prompt(), encoding="utf-8")
            (output_subdir / "prompts" / f"{base_name}_task_prompt.md").write_text(build_task_prompt(packet), encoding="utf-8")
            if revision_request is not None:
                write_verification_document(revision_request, output_subdir / "revision_requests" / f"{base_name}_revision_request.json")
            results.append(result)
        summaries[run_label] = {
            "results": results,
            "revision_requests": revision_requests,
        }
    after_checksums = snapshot_protected_checksums()
    checksum_audit = compare_checksum_snapshots(before_checksums, after_checksums)
    (root / "diagnostics").mkdir(parents=True, exist_ok=True)
    final_summary = {}
    for run_label in (REAL_RUN_LABEL, SYNTHETIC_RUN_LABEL):
        summary = summarize_results(
            summaries[run_label]["results"],
            summaries[run_label]["revision_requests"],
            run_label=run_label,
            checksum_audit=checksum_audit,
        )
        write_verification_document(summary, root / "diagnostics" / f"{run_label}_summary.json")
        (root / "diagnostics" / f"{run_label}_summary.md").write_text(build_diagnostics_markdown(summary), encoding="utf-8")
        final_summary[run_label] = summary
    write_verification_document(
        {
            "before": before_checksums,
            "after": after_checksums,
            "comparison": checksum_audit,
        },
        root / "diagnostics" / "protected_file_checksums.json",
    )
    return final_summary
