"""Diagnostics and human-review reporting for the Builder prototype."""

from __future__ import annotations

from collections import Counter
from typing import Any

from src.engineering_knowledge import model_to_dict

from .output_models import ParsedBuilderOutput


def summarize_builder_run(packets, parsed_outputs, proposals) -> dict[str, Any]:
    missing_field_counter: Counter[str] = Counter()
    support_counter: Counter[str] = Counter()
    validation_error_categories: Counter[str] = Counter()
    provenance_complete = 0
    evidence_complete = 0
    records_with_purpose = 0
    records_with_physical_meaning = 0
    records_with_applicability = 0
    records_with_invalidity = 0
    records_with_implementation = 0
    record_ids = []
    total_valid_records = 0

    for parsed in parsed_outputs:
        for rejected in parsed.rejected_candidates:
            validation_error_categories[rejected.reason] += 1
        for candidate in parsed.valid_records:
            total_valid_records += 1
            record = candidate.record
            record_ids.append(record.record_id)
            if record.provenance.paper_id and record.provenance.source_file and record.provenance.page is not None:
                provenance_complete += 1
            if record.evidence:
                evidence_complete += 1
            if record.purpose:
                records_with_purpose += 1
            else:
                missing_field_counter["purpose"] += 1
            if record.physical_meaning:
                records_with_physical_meaning += 1
            else:
                missing_field_counter["physical_meaning"] += 1
            if record.applicable_materials or record.applicable_regimes:
                records_with_applicability += 1
            else:
                missing_field_counter["applicability"] += 1
            if record.invalidity_conditions:
                records_with_invalidity += 1
            else:
                missing_field_counter["invalidity_conditions"] += 1
            if record.implementation_procedure:
                records_with_implementation += 1
            else:
                missing_field_counter["implementation_guidance"] += 1
            for annotation in candidate.field_support_annotations:
                support_counter[annotation.label] += 1

    duplicate_count = len(record_ids) - len(set(record_ids))
    return {
        "input_packets": len(packets),
        "builder_outputs_received": len(parsed_outputs),
        "records_parsed": sum(len(item.valid_records) + len(item.rejected_candidates) for item in parsed_outputs),
        "records_validated": total_valid_records,
        "records_rejected": sum(len(item.rejected_candidates) for item in parsed_outputs),
        "proposals_generated": len(proposals),
        "missing_field_frequency": dict(sorted(missing_field_counter.items())),
        "direct_vs_inferred_field_counts": dict(sorted(support_counter.items())),
        "evidence_coverage": {
            "records_with_evidence": evidence_complete,
            "records_without_evidence": total_valid_records - evidence_complete,
        },
        "provenance_completeness": {
            "complete_records": provenance_complete,
            "incomplete_records": total_valid_records - provenance_complete,
        },
        "records_with_purpose": records_with_purpose,
        "records_with_physical_meaning": records_with_physical_meaning,
        "records_with_applicability": records_with_applicability,
        "records_with_invalidity_information": records_with_invalidity,
        "records_with_implementation_guidance": records_with_implementation,
        "duplicate_candidate_rate": 0.0 if total_valid_records == 0 else duplicate_count / total_valid_records,
        "validation_error_categories": dict(sorted(validation_error_categories.items())),
        "proposal_status_counts": dict(sorted(Counter(proposal.status.value for proposal in proposals).items())),
    }


def build_diagnostics_markdown(summary: dict[str, Any]) -> str:
    lines = [
        "# Phase 3A2 Builder Diagnostics",
        "",
        f"- Input packets: {summary['input_packets']}",
        f"- Builder outputs received: {summary['builder_outputs_received']}",
        f"- Records parsed: {summary['records_parsed']}",
        f"- Records validated: {summary['records_validated']}",
        f"- Records rejected: {summary['records_rejected']}",
        f"- Proposals generated: {summary['proposals_generated']}",
        "",
        "## Support Label Counts",
        "",
    ]
    for label, count in summary["direct_vs_inferred_field_counts"].items():
        lines.append(f"- {label}: {count}")
    lines.extend(["", "## Missing Field Frequency", ""])
    for field_name, count in summary["missing_field_frequency"].items():
        lines.append(f"- {field_name}: {count}")
    lines.extend(["", "## Coverage", ""])
    lines.append(
        f"- Evidence coverage: {summary['evidence_coverage']['records_with_evidence']}/"
        f"{summary['records_validated']} validated records"
    )
    lines.append(
        f"- Provenance completeness: {summary['provenance_completeness']['complete_records']}/"
        f"{summary['records_validated']} validated records"
    )
    lines.extend(["", "## Validation Categories", ""])
    if summary["validation_error_categories"]:
        for label, count in summary["validation_error_categories"].items():
            lines.append(f"- {label}: {count}")
    else:
        lines.append("- none")
    return "\n".join(lines) + "\n"


def build_review_markdown(parsed_outputs: list[ParsedBuilderOutput], proposals) -> str:
    proposal_status_by_record = {}
    for proposal in proposals:
        payload = proposal.proposed_payload or {}
        record = payload.get("record", {})
        if record.get("record_id"):
            proposal_status_by_record[record["record_id"]] = proposal.status.value

    lines = [
        "# Phase 3A2 Builder Review Table",
        "",
        "| Name | Paper/Page | Purpose | Physical Meaning | Assumptions | Applicability | Invalidity | Implementation | Direct/Inferred | Evidence | Validation | Proposal Status |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for parsed in parsed_outputs:
        for candidate in parsed.valid_records:
            record = candidate.record
            support_labels = ", ".join(sorted({item.label for item in candidate.field_support_annotations}))
            evidence_refs = "; ".join(item.evidence_id for item in record.evidence[:3])
            lines.append(
                "| {name} | {paper} p.{page} | {purpose} | {meaning} | {assumptions} | {applicability} | {invalidity} | {implementation} | {support} | {evidence} | valid | {proposal} |".format(
                    name=record.name,
                    paper=record.source_scope.paper_id,
                    page=record.source_scope.page,
                    purpose=(record.purpose or "").replace("|", "/"),
                    meaning=(record.physical_meaning or "").replace("|", "/"),
                    assumptions="; ".join(item.description for item in record.assumptions).replace("|", "/"),
                    applicability="; ".join(record.applicable_regimes or record.applicable_materials).replace("|", "/"),
                    invalidity="; ".join(item.description for item in record.invalidity_conditions).replace("|", "/"),
                    implementation="; ".join(step.instruction for step in record.implementation_procedure).replace("|", "/"),
                    support=support_labels,
                    evidence=evidence_refs,
                    proposal=proposal_status_by_record.get(record.record_id, "missing"),
                )
            )
        for rejected in parsed.rejected_candidates:
            lines.append(
                f"| {rejected.candidate_name} | {parsed.source_packet_id} |  |  |  |  |  |  |  |  | rejected: {rejected.reason} | n/a |"
            )
    return "\n".join(lines) + "\n"
