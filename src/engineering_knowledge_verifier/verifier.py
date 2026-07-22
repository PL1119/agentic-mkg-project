"""Offline Verifier orchestration for the Phase 3A3 prototype."""

from __future__ import annotations

import argparse
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from src.engineering_knowledge import VerificationStatus, generate_verification_id, model_to_dict, write_json_file

from .checks import run_deterministic_checks
from .constants import (
    ASSESSMENT_MODE,
    PROJECT_ROOT,
    VERIFIER_IDENTITY,
    VERIFIER_OUTPUT_ROOT,
    VERIFIER_OUTPUT_SCHEMA_VERSION,
    VERIFIER_VERSION,
)
from .diagnostics import build_review_report_markdown, build_verifier_diagnostics_markdown, summarize_verifier_run
from .input_packets import build_verifier_packets, inspect_phase3a2_outputs
from .output_models import (
    CategoryStatus,
    EngineeringKnowledgeVerificationResult,
    ParsedVerifierOutput,
    RecommendedLifecycleStatus,
    VerifierOutput,
)
from .parser import parse_verifier_output
from .proposal_review import build_reviewed_proposal
from .prompt_builder import build_verifier_prompt_bundle


def _now_timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _aggregate_recommendation(category_results) -> tuple[VerificationStatus, RecommendedLifecycleStatus, str]:
    statuses = [item.status for item in category_results]
    if any(item.status == CategoryStatus.CONTRADICTED and item.severity.value == "critical" for item in category_results):
        return (
            VerificationStatus.REJECTED,
            RecommendedLifecycleStatus.REJECTED,
            "Critical contradiction detected in deterministic review.",
        )
    if any(item.status == CategoryStatus.CONTRADICTED for item in category_results):
        return (
            VerificationStatus.CONTESTED,
            RecommendedLifecycleStatus.CONTESTED,
            "Meaningful contradiction detected; record should be contested pending deeper review.",
        )
    if any(item.status == CategoryStatus.UNSUPPORTED and item.severity.value == "critical" for item in category_results):
        return (
            VerificationStatus.REJECTED,
            RecommendedLifecycleStatus.REJECTED,
            "Critical unsupported claim detected in deterministic review.",
        )
    if any(item.status == CategoryStatus.UNSUPPORTED and item.severity.value in {"major", "critical"} for item in category_results):
        return (
            VerificationStatus.CONTESTED,
            RecommendedLifecycleStatus.CONTESTED,
            "Major unsupported scientific claims were detected.",
        )
    if any(item.status == CategoryStatus.INSUFFICIENT_INFORMATION for item in category_results):
        return (
            VerificationStatus.UNVERIFIED,
            RecommendedLifecycleStatus.UNDER_REVIEW,
            "Important scientific information remains incomplete; under_review is recommended.",
        )
    if all(item.status in {CategoryStatus.SUPPORTED, CategoryStatus.NOT_APPLICABLE} for item in category_results):
        return (
            VerificationStatus.VERIFIED,
            RecommendedLifecycleStatus.VERIFIED,
            "All reviewed categories are supported by the deterministic prototype.",
        )
    if all(item.status in {CategoryStatus.SUPPORTED, CategoryStatus.SUPPORTED_WITH_LIMITATIONS, CategoryStatus.NOT_APPLICABLE} for item in category_results):
        return (
            VerificationStatus.VERIFIED_WITH_LIMITATIONS,
            RecommendedLifecycleStatus.VERIFIED_WITH_LIMITATIONS,
            "The record is usable only with explicit limitations and conservative human review.",
        )
    return (
        VerificationStatus.UNVERIFIED,
        RecommendedLifecycleStatus.PROPOSED,
        "The record remains a proposal because the deterministic review is not decisive.",
    )


def build_verification_result(packet: dict[str, Any], *, timestamp: str | None = None) -> EngineeringKnowledgeVerificationResult:
    created_at = timestamp or _now_timestamp()
    category_results, deterministic_failures = run_deterministic_checks(packet)
    overall_status, recommended_lifecycle, overall_summary = _aggregate_recommendation(category_results)
    supported_claims = []
    unsupported_claims = []
    contradicted_claims = []
    missing_information = []
    limitations = list(packet.get("builder_unsupported_notes", []))
    requested_revisions = []
    evidence_ids = sorted({evidence["evidence_id"] for evidence in packet.get("source_evidence", []) if evidence.get("evidence_id")})
    for item in category_results:
        if item.status == CategoryStatus.SUPPORTED:
            supported_claims.append(f"{item.category.value}: {item.summary}")
        elif item.status == CategoryStatus.SUPPORTED_WITH_LIMITATIONS:
            supported_claims.append(f"{item.category.value}: {item.summary}")
            limitations.extend(item.required_follow_up or [])
        elif item.status == CategoryStatus.UNSUPPORTED:
            unsupported_claims.append(f"{item.category.value}: {item.summary}")
            requested_revisions.extend(item.required_follow_up or [item.summary])
        elif item.status == CategoryStatus.CONTRADICTED:
            contradicted_claims.append(f"{item.category.value}: {item.summary}")
            requested_revisions.extend(item.required_follow_up or [item.summary])
        elif item.status == CategoryStatus.INSUFFICIENT_INFORMATION:
            missing_information.append(f"{item.category.value}: {item.summary}")
            requested_revisions.extend(item.required_follow_up or [])
    verification_id = generate_verification_id(
        subject_record_id=packet["engineering_record"]["record_id"],
        verifier=VERIFIER_IDENTITY,
        verification_categories=[item.category.value for item in category_results],
        overall_status=overall_status.value,
        findings=[item.summary for item in category_results],
        evidence=evidence_ids,
    )
    return EngineeringKnowledgeVerificationResult(
        verification_id=verification_id,
        subject_record_id=packet["engineering_record"]["record_id"],
        verifier=VERIFIER_IDENTITY,
        verification_categories=[item.category.value for item in category_results],
        overall_status=overall_status,
        findings=[item.summary for item in category_results] + deterministic_failures,
        limitations=sorted(set(limitations)),
        evidence=evidence_ids,
        timestamp=created_at,
        rationale="Deterministic offline verifier prototype output. Scientific judgment remains conservative and non-authoritative.",
        source_proposal_id=packet["update_proposal"]["proposal_id"],
        verifier_packet_id=packet["verifier_packet_id"],
        verifier_identity=VERIFIER_IDENTITY,
        verifier_version=VERIFIER_VERSION,
        category_results=category_results,
        overall_summary=overall_summary,
        supported_claims=supported_claims,
        unsupported_claims=unsupported_claims,
        contradicted_claims=contradicted_claims,
        missing_information=sorted(set(missing_information)),
        requested_revisions=sorted(set(requested_revisions)),
        recommended_lifecycle_status=recommended_lifecycle,
        schema_version=VERIFIER_OUTPUT_SCHEMA_VERSION,
        authoritative=False,
        assessment_mode=ASSESSMENT_MODE,
    )


def build_verifier_output_for_packet(packet: dict[str, Any], *, timestamp: str | None = None) -> VerifierOutput:
    verification_result = build_verification_result(packet, timestamp=timestamp)
    _, deterministic_failures = run_deterministic_checks(packet)
    return VerifierOutput(
        verifier_packet_id=packet["verifier_packet_id"],
        verification_result=verification_result,
        deterministic_failures=deterministic_failures,
        authoritative=False,
    )


def _load_synthetic_case_specs() -> list[dict[str, Any]]:
    fixture_path = PROJECT_ROOT / "tests" / "engineering_knowledge_verifier" / "fixtures" / "synthetic_negative_cases.json"
    if not fixture_path.exists():
        return []
    return json.loads(fixture_path.read_text(encoding="utf-8"))


def _apply_case_spec(base_packet: dict[str, Any], case_spec: dict[str, Any]) -> dict[str, Any]:
    packet = json.loads(json.dumps(base_packet))
    for mutation in case_spec.get("mutations", []):
        target = packet
        path = mutation["path"].split(".")
        for part in path[:-1]:
            if part.isdigit():
                target = target[int(part)]
            else:
                target = target[part]
        last = path[-1]
        if mutation["op"] == "remove":
            if last.isdigit():
                del target[int(last)]
            else:
                target.pop(last, None)
        elif mutation["op"] == "set":
            target[int(last) if last.isdigit() else last] = mutation.get("value")
        else:
            raise ValueError(f"Unsupported mutation op {mutation['op']!r}")
    return packet


def evaluate_synthetic_negative_cases(real_packets: list[dict[str, Any]]) -> list[dict[str, Any]]:
    packets_by_source = {packet["source_builder_packet_id"]: packet for packet in real_packets}
    results = []
    for spec in _load_synthetic_case_specs():
        base_packet = packets_by_source[spec["base_builder_packet_id"]]
        mutated_packet = _apply_case_spec(base_packet, spec)
        output = build_verifier_output_for_packet(mutated_packet)
        parsed = parse_verifier_output(json.dumps(model_to_dict(output)), mutated_packet)
        detected = False
        if parsed.verification_result is not None:
            for check in parsed.verification_result.category_results:
                if check.category.value == spec["expected_category"] and check.status.value == spec["expected_status"]:
                    detected = True
                    break
        results.append(
            {
                "case_id": spec["case_id"],
                "description": spec["description"],
                "expected_category": spec["expected_category"],
                "expected_status": spec["expected_status"],
                "detected": detected,
                "recommended_lifecycle_status": (
                    parsed.verification_result.recommended_lifecycle_status.value
                    if parsed.verification_result is not None
                    else "parser_failure"
                ),
            }
        )
    return results


def run_offline_verifier_pilot(output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or VERIFIER_OUTPUT_ROOT
    packets_dir = root / "packets"
    raw_dir = root / "raw_outputs"
    results_dir = root / "verification_results"
    reviewed_dir = root / "reviewed_proposals"
    rejected_dir = root / "rejected_outputs"
    diagnostics_dir = root / "diagnostics"
    reports_dir = root / "review_reports"
    for directory in (packets_dir, raw_dir, results_dir, reviewed_dir, rejected_dir, diagnostics_dir, reports_dir):
        directory.mkdir(parents=True, exist_ok=True)
        for existing in directory.glob("*"):
            if existing.is_file():
                existing.unlink()

    inspection = inspect_phase3a2_outputs()
    packets = [model_to_dict(packet) for packet in build_verifier_packets()]
    parsed_outputs: list[ParsedVerifierOutput] = []
    reviewed_proposals = []
    prompt_manifest = []
    for packet in packets:
        write_json_file(packet, packets_dir / f"{packet['verifier_packet_id']}.json")
        prompt_bundle = build_verifier_prompt_bundle(packet)
        prompt_manifest.append(
            {
                "verifier_packet_id": packet["verifier_packet_id"],
                "system_prompt_file": "prompts/engineering_knowledge_verifier/verifier_system_prompt.md",
                "task_prompt_file": "prompts/engineering_knowledge_verifier/verifier_task_prompt.md",
                "system_prompt_preview": prompt_bundle["system_prompt"][:240],
                "task_prompt_preview": prompt_bundle["task_prompt"][:480],
            }
        )
        output = build_verifier_output_for_packet(packet)
        raw_path = write_json_file(output, raw_dir / f"{packet['verifier_packet_id']}.json")
        parsed = parse_verifier_output(raw_path.read_text(encoding="utf-8"), packet, raw_output_path=raw_path)
        parsed_outputs.append(parsed)
        if parsed.verification_result is not None:
            write_json_file(parsed.verification_result, results_dir / f"{parsed.verification_result.verification_id}.json")
            reviewed = build_reviewed_proposal(packet, parsed.verification_result)
            reviewed_proposals.append(reviewed)
            write_json_file(reviewed, reviewed_dir / f"{reviewed.proposal_id}.json")
        if parsed.parser_errors:
            write_json_file(
                {
                    "verifier_packet_id": packet["verifier_packet_id"],
                    "parser_errors": parsed.parser_errors,
                    "raw_output_path": raw_path.as_posix() if not raw_path.is_relative_to(PROJECT_ROOT) else raw_path.relative_to(PROJECT_ROOT).as_posix(),
                },
                rejected_dir / f"{packet['verifier_packet_id']}.json",
            )
    synthetic_case_results = evaluate_synthetic_negative_cases(packets)
    summary = summarize_verifier_run(packets, parsed_outputs, reviewed_proposals, synthetic_case_results)
    summary["input_source_selection"] = inspection
    write_json_file(summary, diagnostics_dir / "summary.json")
    (diagnostics_dir / "summary.md").write_text(build_verifier_diagnostics_markdown(summary), encoding="utf-8")
    write_json_file(prompt_manifest, diagnostics_dir / "prompt_manifest.json")
    write_json_file(synthetic_case_results, diagnostics_dir / "synthetic_negative_case_results.json")
    (reports_dir / "pilot_review_report.md").write_text(build_review_report_markdown(packets, parsed_outputs), encoding="utf-8")
    (reports_dir / "synthetic_negative_case_report.md").write_text(
        "\n".join(
            ["# Synthetic Negative Case Report", ""]
            + [
                f"- {item['case_id']}: expected {item['expected_category']} -> {item['expected_status']}; detected={item['detected']}; lifecycle={item['recommended_lifecycle_status']}"
                for item in synthetic_case_results
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the offline Phase 3A3 Verifier pilot.")
    parser.add_argument("--output-root", type=Path, default=VERIFIER_OUTPUT_ROOT)
    args = parser.parse_args()
    summary = run_offline_verifier_pilot(output_root=args.output_root)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
