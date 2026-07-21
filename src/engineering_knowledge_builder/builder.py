"""Offline Builder prototype that emits non-authoritative engineering records."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, UTC
from pathlib import Path
from typing import Any

from src.engineering_knowledge import (
    Condition,
    ConditionType,
    EngineeringKnowledgeRecord,
    Evidence,
    EvidenceStrength,
    EvidenceType,
    ExtractionStatus,
    ImplementationStep,
    ProposalStatus,
    Provenance,
    Quantity,
    RecordType,
    SourceScope,
    VerificationStatus,
    generate_evidence_id,
    generate_record_id,
    model_to_dict,
    write_json_file,
)

from .constants import BUILDER_OUTPUT_SCHEMA_VERSION, BUILDER_VERSION
from .diagnostics import build_diagnostics_markdown, build_review_markdown, summarize_builder_run
from .input_packets import BUILDER_INPUT_SCHEMA_VERSION, BuilderInputPacket, build_pilot_packets, inspect_available_source_artifacts
from .output_models import BuilderOutput, FieldSupportAnnotation
from .parser import ParsedBuilderOutput, parse_builder_output
from .proposal_conversion import convert_records_to_add_record_proposals
from .prompt_builder import build_builder_prompt_bundle


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_knowledge_builder_prototype"


def _now_timestamp() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _record_type_from_kind(kind: str | None) -> RecordType:
    kind_normalized = str(kind or "").strip().lower()
    if kind_normalized == "model":
        return RecordType.MODEL
    if "correlation" in kind_normalized:
        return RecordType.EMPIRICAL_CORRELATION
    return RecordType.EQUATION


def _normalize_equation_text(value: str) -> str:
    return " ".join(str(value or "").strip().split())


def _make_evidence(packet: BuilderInputPacket) -> list[Evidence]:
    evidence_items: list[Evidence] = []
    for item in packet.evidence:
        evidence_text = str(item.evidence_text or "").strip()
        if not evidence_text:
            continue
        evidence_items.append(
            Evidence(
                evidence_id=generate_evidence_id(
                    paper_id=packet.paper_id,
                    source_file=packet.source_file,
                    page=packet.page,
                    section_id=packet.section_id,
                    chunk_id=item.chunk_id or packet.chunk_id,
                    evidence_text=evidence_text,
                ),
                paper_id=packet.paper_id,
                source_file=packet.source_file,
                page=packet.page,
                section_id=packet.section_id,
                section_name=packet.section_name,
                chunk_id=item.chunk_id or packet.chunk_id,
                evidence_text=evidence_text,
                evidence_type=EvidenceType.TEXT if item.evidence_kind != "verified_equation_evidence" else EvidenceType.PARAPHRASE,
                direct_quotation=item.direct_quotation,
                extraction_agent=BUILDER_VERSION,
                evidence_strength=EvidenceStrength.MODERATE,
            )
        )
    equation_evidence_text = packet.equation_text.strip()
    if equation_evidence_text:
        evidence_items.append(
            Evidence(
                evidence_id=generate_evidence_id(
                    paper_id=packet.paper_id,
                    source_file=packet.source_file,
                    page=packet.page,
                    section_id=packet.section_id,
                    chunk_id=packet.chunk_id,
                    evidence_text=equation_evidence_text,
                ),
                paper_id=packet.paper_id,
                source_file=packet.source_file,
                page=packet.page,
                section_id=packet.section_id,
                section_name=packet.section_name,
                chunk_id=packet.chunk_id,
                evidence_text=equation_evidence_text,
                evidence_type=EvidenceType.EQUATION,
                direct_quotation=True,
                extraction_agent=BUILDER_VERSION,
                evidence_strength=EvidenceStrength.STRONG,
            )
        )
    return evidence_items


def _support_for(field_path: str, label: str, evidence_ids: list[str], *, rationale: str | None = None) -> FieldSupportAnnotation:
    warning = None
    confidence = None
    if label == "inferred":
        warning = "Inferred Builder field. Non-authoritative until later review."
        confidence = "moderate"
    return FieldSupportAnnotation(
        field_path=field_path,
        label=label,
        supporting_evidence_ids=evidence_ids,
        rationale=rationale,
        confidence=confidence,
        warning=warning,
    )


def _build_implementation_steps(packet: BuilderInputPacket, evidence_ids: list[str]) -> list[ImplementationStep]:
    output_label = packet.equation_name or packet.equation_id or "the target quantity"
    input_names = sorted(
        {
            item.get("name") or item.get("symbol") or item.get("meaning")
            for item in packet.variable_definitions
            if isinstance(item, dict)
        }
        | set(packet.assumptions)
    )
    input_names = [value for value in input_names if value]
    steps = [
        ImplementationStep(
            order=1,
            instruction=f"Collect the source-scoped inputs and parameters needed to evaluate {output_label}.",
            required_inputs=input_names,
            produced_outputs=[],
            unit_notes=[],
            warnings=["This step is inferred from the source packet and is not yet authoritative."],
            supporting_evidence=evidence_ids,
        ),
        ImplementationStep(
            order=2,
            instruction="Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.",
            required_inputs=input_names,
            produced_outputs=[output_label],
            unit_notes=[],
            warnings=["Do not assume unsupported units, calibration constants, or validity ranges."],
            supporting_evidence=evidence_ids,
        ),
    ]
    return steps


def _build_field_support_annotations(
    packet: BuilderInputPacket,
    evidence_ids: list[str],
    *,
    physical_meaning: str | None,
    assumptions: list[Condition],
) -> list[FieldSupportAnnotation]:
    field_support = [
        _support_for("purpose", "inferred", evidence_ids, rationale="Purpose is inferred from the equation name and packet evidence."),
        _support_for(
            "implementation_procedure",
            "inferred",
            evidence_ids,
            rationale="Implementation steps are derived from the equation text and explicit packet inputs without adding unsupported scientific claims.",
        ),
        _support_for("invalidity_conditions", "unknown", evidence_ids[:1]),
    ]
    if physical_meaning:
        field_support.append(
            _support_for(
                "physical_meaning",
                "inferred",
                evidence_ids,
                rationale="Physical meaning is inferred cautiously from the explicitly listed phenomena in the packet.",
            )
        )
    else:
        field_support.append(_support_for("physical_meaning", "unknown", evidence_ids[:1]))

    if assumptions:
        field_support.append(_support_for("assumptions", "direct", evidence_ids[:1]))
    else:
        field_support.append(_support_for("assumptions", "unknown", evidence_ids[:1]))
    if packet.phenomena:
        field_support.append(
            _support_for(
                "applicable_regimes",
                "inferred",
                evidence_ids,
                rationale="Applicability is limited to the source-scoped phenomena named in the packet; no broader material or regime range is introduced.",
            )
        )
    else:
        field_support.append(_support_for("applicable_regimes", "unknown", evidence_ids[:1]))
    return field_support


def build_candidate_record(packet: BuilderInputPacket, *, timestamp: str | None = None) -> EngineeringKnowledgeRecord:
    created_at = timestamp or _now_timestamp()
    record_type = _record_type_from_kind(packet.equation_kind)
    evidence = _make_evidence(packet)
    evidence_ids = [item.evidence_id for item in evidence]
    equation_name = packet.equation_name or packet.equation_id or packet.equation_text
    outputs = [Quantity(name=equation_name, role="output", source_evidence=evidence_ids[:1])] if equation_name else []

    variables: list[Quantity] = []
    for variable in packet.variable_definitions:
        if not isinstance(variable, dict):
            continue
        variable_name = variable.get("meaning") or variable.get("symbol")
        if not variable_name:
            continue
        variables.append(
            Quantity(
                name=str(variable_name),
                symbol=variable.get("symbol"),
                role=str(variable.get("type") or "variable").lower(),
                description=variable.get("meaning"),
                source_evidence=evidence_ids[:1],
            )
        )

    assumptions = [
        Condition(
            condition_type=ConditionType.ASSUMPTION,
            description=item,
            directly_extracted=True,
            evidence=evidence_ids[:1],
        )
        for item in packet.assumptions
        if item
    ]

    purpose = f"Computes or represents {equation_name.lower()}." if equation_name else None
    physical_meaning = None
    if packet.phenomena:
        physical_meaning = f"Represents the source-scoped behavior associated with {', '.join(packet.phenomena)}."

    applicable_regimes = [f"Source-scoped context involving {item}" for item in packet.phenomena] if packet.phenomena else []
    record = EngineeringKnowledgeRecord(
        record_id=generate_record_id(
            record_type=record_type,
            paper_id=packet.paper_id,
            page=packet.page,
            section_id=packet.section_id,
            chunk_id=packet.chunk_id,
            normalized_equation=_normalize_equation_text(packet.equation_text),
            name=equation_name,
        ),
        record_type=record_type,
        name=equation_name,
        source_scope=SourceScope(
            paper_id=packet.paper_id,
            source_file=packet.source_file,
            page=packet.page,
            section_id=packet.section_id,
            section_name=packet.section_name,
            chunk_id=packet.chunk_id,
        ),
        provenance=Provenance(
            paper_id=packet.paper_id,
            source_file=packet.source_file,
            page=packet.page,
            section_id=packet.section_id,
            section_name=packet.section_name,
            chunk_id=packet.chunk_id,
            source_artifact=packet.source_artifact_path,
            extracting_actor=BUILDER_VERSION,
            created_at=created_at,
        ),
        extraction_status=ExtractionStatus.PROPOSED,
        verification_status=VerificationStatus.UNVERIFIED,
        created_by=BUILDER_VERSION,
        created_at=created_at,
        original_equation=packet.equation_text,
        normalized_equation=_normalize_equation_text(packet.equation_text),
        purpose=purpose,
        physical_meaning=physical_meaning,
        outputs=outputs,
        variables=variables,
        assumptions=assumptions,
        applicable_regimes=applicable_regimes,
        implementation_procedure=_build_implementation_steps(packet, evidence_ids),
        evidence=evidence,
        evidence_strength=EvidenceStrength.MODERATE,
        notes=[f"Source packet {packet.packet_id} was generated under {BUILDER_INPUT_SCHEMA_VERSION}."],
    )
    return record


def build_output_for_packet(packet: BuilderInputPacket, *, timestamp: str | None = None) -> BuilderOutput:
    created_at = timestamp or _now_timestamp()
    record = build_candidate_record(packet, timestamp=created_at)
    field_support = _build_field_support_annotations(
        packet,
        [item.evidence_id for item in record.evidence],
        physical_meaning=record.physical_meaning,
        assumptions=record.assumptions,
    )
    unsupported_notes = []
    if not record.physical_meaning:
        unsupported_notes.append("physical_meaning unsupported directly by the packet and left inferred-or-absent only")
    unsupported_notes.append("units left unknown when the packet does not provide explicit support")
    unsupported_notes.append("invalidity_conditions left absent when the packet does not provide explicit support")
    confidence_notes = [
        "Builder output is non-authoritative and intended for later review only.",
        f"Record evidence strength is {record.evidence_strength.value}.",
    ]
    inferred_annotations = [model_to_dict(item) for item in field_support if item.label == "inferred"]
    return BuilderOutput(
        source_packet_id=packet.packet_id,
        builder_version=BUILDER_VERSION,
        timestamp=created_at,
        candidate_records=[model_to_dict(record)],
        field_support_annotations=[model_to_dict(item) for item in field_support],
        confidence_notes=confidence_notes,
        unsupported_notes=unsupported_notes,
        inferred_field_annotations=inferred_annotations,
        rejected_candidates=[],
    )


def run_offline_builder_pilot(output_root: Path | None = None) -> dict[str, Any]:
    root = output_root or OUTPUT_ROOT
    packets_dir = root / "packets"
    raw_dir = root / "raw_outputs"
    validated_dir = root / "validated_records"
    rejected_dir = root / "rejected_records"
    proposals_dir = root / "update_proposals"
    diagnostics_dir = root / "diagnostics"
    for directory in (packets_dir, raw_dir, validated_dir, rejected_dir, proposals_dir, diagnostics_dir):
        directory.mkdir(parents=True, exist_ok=True)
        for existing in directory.glob("*"):
            if existing.is_file():
                existing.unlink()

    packets = build_pilot_packets()
    source_audit = inspect_available_source_artifacts()
    parsed_outputs: list[ParsedBuilderOutput] = []
    proposal_records = []
    prompt_manifest = []

    for packet in packets:
        packet_path = write_json_file(packet, packets_dir / f"{packet.packet_id}.json")
        prompt_bundle = build_builder_prompt_bundle(packet)
        prompt_manifest.append(
            {
                "packet_id": packet.packet_id,
                "system_prompt_file": "prompts/engineering_knowledge_builder/builder_system_prompt.md",
                "task_prompt_file": "prompts/engineering_knowledge_builder/builder_task_prompt.md",
                "system_prompt_preview": prompt_bundle["system_prompt"][:240],
                "task_prompt_preview": prompt_bundle["task_prompt"][:480],
            }
        )
        output = build_output_for_packet(packet)
        raw_path = write_json_file(output, raw_dir / f"{packet.packet_id}.json")
        parsed = parse_builder_output(raw_path.read_text(encoding="utf-8"), packet, raw_output_path=raw_path)
        parsed_outputs.append(parsed)
        for candidate in parsed.valid_records:
            write_json_file(candidate.record, validated_dir / f"{candidate.record.record_id}.json")
        if parsed.rejected_candidates or parsed.parser_errors:
            raw_output_ref = (
                raw_path.relative_to(PROJECT_ROOT).as_posix()
                if raw_path.is_relative_to(PROJECT_ROOT)
                else raw_path.as_posix()
            )
            write_json_file(
                {
                    "packet_id": packet.packet_id,
                    "parser_errors": parsed.parser_errors,
                    "rejected_candidates": [model_to_dict(item) for item in parsed.rejected_candidates],
                    "raw_output_path": raw_output_ref,
                },
                rejected_dir / f"{packet.packet_id}.json",
            )
        proposals = convert_records_to_add_record_proposals(parsed.valid_records, packet, raw_output_path=raw_path)
        for proposal in proposals:
            write_json_file(proposal, proposals_dir / f"{proposal.proposal_id}.json")
        proposal_records.extend(proposals)

    summary = summarize_builder_run(packets, parsed_outputs, proposal_records)
    summary["source_artifact_choice"] = source_audit
    write_json_file(summary, diagnostics_dir / "summary.json")
    (diagnostics_dir / "summary.md").write_text(build_diagnostics_markdown(summary), encoding="utf-8")
    (diagnostics_dir / "review_table.md").write_text(
        build_review_markdown(parsed_outputs, proposal_records),
        encoding="utf-8",
    )
    write_json_file(source_audit, diagnostics_dir / "source_artifact_audit.json")
    write_json_file(prompt_manifest, diagnostics_dir / "prompt_manifest.json")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the offline Phase 3A2 Builder pilot.")
    parser.add_argument("--output-root", type=Path, default=OUTPUT_ROOT)
    args = parser.parse_args()
    summary = run_offline_builder_pilot(output_root=args.output_root)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
