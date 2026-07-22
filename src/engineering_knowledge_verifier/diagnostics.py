"""Diagnostics and human-review reporting for the Phase 3A3 Verifier prototype."""

from __future__ import annotations

from collections import Counter
from typing import Any


def summarize_verifier_run(real_packets, parsed_outputs, reviewed_proposals, synthetic_case_results) -> dict[str, Any]:
    category_counter: Counter[str] = Counter()
    status_counter: Counter[str] = Counter()
    lifecycle_counter: Counter[str] = Counter()
    deterministic_failures = 0
    missing_information = 0
    applicability_concerns = 0
    implementation_concerns = 0
    invalidity_info = 0
    inferred_accepted = 0
    inferred_limited = 0
    inferred_rejected = 0
    supported_findings = 0
    supported_with_limitations = 0
    unsupported = 0
    contradicted = 0
    insufficient = 0
    not_applicable = 0
    not_checked = 0
    provenance_complete = 0
    evidence_complete = 0
    records_requiring_revision = 0

    for parsed in parsed_outputs:
        if parsed.deterministic_failures:
            deterministic_failures += len(parsed.deterministic_failures)
        if parsed.verification_result is None:
            continue
        record = parsed.verification_result
        lifecycle_counter[record.recommended_lifecycle_status.value] += 1
        if record.requested_revisions:
            records_requiring_revision += 1
        if record.missing_information:
            missing_information += 1
        if record.evidence:
            evidence_complete += 1
        if record.evidence and record.subject_record_id and record.source_proposal_id:
            provenance_complete += 1
        for check in record.category_results:
            category_counter[check.category.value] += 1
            status_counter[check.status.value] += 1
            if check.status == check.status.SUPPORTED:
                supported_findings += 1
            elif check.status == check.status.SUPPORTED_WITH_LIMITATIONS:
                supported_with_limitations += 1
            elif check.status == check.status.UNSUPPORTED:
                unsupported += 1
            elif check.status == check.status.CONTRADICTED:
                contradicted += 1
            elif check.status == check.status.INSUFFICIENT_INFORMATION:
                insufficient += 1
            elif check.status == check.status.NOT_APPLICABLE:
                not_applicable += 1
            elif check.status == check.status.NOT_CHECKED:
                not_checked += 1
            if check.category.value in {"MATERIAL_APPLICABILITY", "REGIME_APPLICABILITY"} and check.status.value in {"unsupported", "contradicted", "insufficient_information"}:
                applicability_concerns += 1
            if check.category.value == "IMPLEMENTATION" and check.status.value in {"unsupported", "contradicted", "insufficient_information"}:
                implementation_concerns += 1
            if check.category.value == "INVALIDITY" and check.status.value in {"supported", "supported_with_limitations"}:
                invalidity_info += 1
            if check.category.value == "INFERENCE":
                if check.status.value == "supported":
                    inferred_accepted += 1
                elif check.status.value == "supported_with_limitations":
                    inferred_limited += 1
                elif check.status.value in {"unsupported", "contradicted"}:
                    inferred_rejected += 1

    synthetic_total = len(synthetic_case_results)
    synthetic_detected = sum(1 for item in synthetic_case_results if item.get("detected"))
    return {
        "verifier_packets": len(real_packets),
        "outputs_received": len(parsed_outputs),
        "outputs_parsed": sum(1 for item in parsed_outputs if not item.parser_errors),
        "results_validated": sum(1 for item in parsed_outputs if item.verification_result is not None),
        "results_rejected": sum(len(item.rejected_outputs) for item in parsed_outputs) + sum(1 for item in parsed_outputs if item.parser_errors),
        "category_result_counts": dict(sorted(category_counter.items())),
        "category_status_counts": dict(sorted(status_counter.items())),
        "supported_findings": supported_findings,
        "supported_with_limitations_findings": supported_with_limitations,
        "unsupported_findings": unsupported,
        "contradicted_findings": contradicted,
        "insufficient_information_findings": insufficient,
        "not_applicable_count": not_applicable,
        "not_checked_count": not_checked,
        "recommended_lifecycle_statuses": dict(sorted(lifecycle_counter.items())),
        "records_requiring_revision": records_requiring_revision,
        "records_missing_information": missing_information,
        "records_with_applicability_concerns": applicability_concerns,
        "records_with_implementation_concerns": implementation_concerns,
        "records_with_invalidity_information": invalidity_info,
        "inferred_claims_accepted": inferred_accepted,
        "inferred_claims_limited": inferred_limited,
        "inferred_claims_rejected": inferred_rejected,
        "evidence_coverage": {
            "results_with_evidence": evidence_complete,
            "results_without_evidence": len(real_packets) - evidence_complete,
        },
        "provenance_completeness": {
            "complete_results": provenance_complete,
            "incomplete_results": len(real_packets) - provenance_complete,
        },
        "deterministic_check_failures": deterministic_failures,
        "synthetic_negative_case_detection_rate": {
            "detected": synthetic_detected,
            "total": synthetic_total,
            "rate": 0.0 if synthetic_total == 0 else synthetic_detected / synthetic_total,
        },
    }


def build_verifier_diagnostics_markdown(summary: dict[str, Any]) -> str:
    lines = [
        "# Phase 3A3 Verifier Diagnostics",
        "",
        f"- Verifier packets: {summary['verifier_packets']}",
        f"- Outputs received: {summary['outputs_received']}",
        f"- Outputs parsed: {summary['outputs_parsed']}",
        f"- Results validated: {summary['results_validated']}",
        f"- Results rejected: {summary['results_rejected']}",
        f"- Deterministic check failures: {summary['deterministic_check_failures']}",
        "",
        "## Lifecycle Recommendations",
        "",
    ]
    for label, count in summary["recommended_lifecycle_statuses"].items():
        lines.append(f"- {label}: {count}")
    lines.extend(["", "## Category Status Counts", ""])
    for label, count in summary["category_status_counts"].items():
        lines.append(f"- {label}: {count}")
    lines.extend(
        [
            "",
            "## Synthetic Negative Cases",
            "",
            f"- Detected: {summary['synthetic_negative_case_detection_rate']['detected']}/{summary['synthetic_negative_case_detection_rate']['total']}",
        ]
    )
    return "\n".join(lines) + "\n"


def build_review_report_markdown(real_packets, parsed_outputs) -> str:
    parsed_by_packet = {item.verifier_packet_id: item for item in parsed_outputs}
    lines = [
        "# Phase 3A3 Human Review Report",
        "",
        "| Record | Source | Equation | Builder Status | Major Direct Claims | Major Inferred Claims | Category Results | Applicability | Implementation | Missing Information | Limitations | Requested Revisions | Recommended Lifecycle | Evidence | Human Review |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for packet in real_packets:
        parsed = parsed_by_packet.get(packet["verifier_packet_id"])
        if not parsed or not parsed.verification_result:
            lines.append(f"| {packet['engineering_record'].get('name')} | {packet['source_provenance'].get('paper_id')} p.{packet['source_provenance'].get('page')} |  | proposed |  |  | parser failure |  |  |  |  |  |  |  | yes |")
            continue
        result = parsed.verification_result
        annotations = parsed.field_support_annotations
        direct_claims = [item.field_path for item in annotations if item.label == "direct"]
        inferred_claims = [item.field_path for item in annotations if item.label == "inferred"]
        category_text = "; ".join(f"{check.category.value}:{check.status.value}" for check in result.category_results)
        applicability = "; ".join(
            check.status.value
            for check in result.category_results
            if check.category.value in {"MATERIAL_APPLICABILITY", "REGIME_APPLICABILITY"}
        )
        implementation = next(
            (check.status.value for check in result.category_results if check.category.value == "IMPLEMENTATION"),
            "",
        )
        lines.append(
            "| {name} | {paper} p.{page} | {equation} | {builder_status} | {direct_claims} | {inferred_claims} | {category_text} | {applicability} | {implementation} | {missing} | {limitations} | {revisions} | {lifecycle} | {evidence} | {human_review} |".format(
                name=packet["engineering_record"].get("name", ""),
                paper=packet["source_provenance"].get("paper_id", ""),
                page=packet["source_provenance"].get("page", ""),
                equation=str(packet.get("original_equation_text") or "").replace("|", "/"),
                builder_status=packet["engineering_record"].get("extraction_status", ""),
                direct_claims=", ".join(direct_claims).replace("|", "/"),
                inferred_claims=", ".join(inferred_claims).replace("|", "/"),
                category_text=category_text.replace("|", "/"),
                applicability=applicability,
                implementation=implementation,
                missing="; ".join(result.missing_information).replace("|", "/"),
                limitations="; ".join(result.limitations).replace("|", "/"),
                revisions="; ".join(result.requested_revisions).replace("|", "/"),
                lifecycle=result.recommended_lifecycle_status.value,
                evidence="; ".join(result.evidence[:4]),
                human_review="yes" if result.recommended_lifecycle_status.value != "verified" else "recommended",
            )
        )
    return "\n".join(lines) + "\n"
