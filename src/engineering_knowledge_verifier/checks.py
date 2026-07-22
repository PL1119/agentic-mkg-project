"""Deterministic verification checks for the Phase 3A3 offline Verifier."""

from __future__ import annotations

import re
from typing import Any

from src.engineering_knowledge_builder.output_models import FieldSupportAnnotation

from .output_models import CategoryStatus, Severity, VerificationCategory, VerificationCheckResult


_PLACEHOLDER_PATTERN = re.compile(r"\b(tbd|unknown|placeholder|n/?a)\b", re.IGNORECASE)


def _annotation_map(annotations: list[FieldSupportAnnotation]) -> dict[str, FieldSupportAnnotation]:
    normalized = {}
    for item in annotations:
        if isinstance(item, dict):
            normalized[str(item.get("field_path", ""))] = FieldSupportAnnotation(**item)
        else:
            normalized[item.field_path] = item
    return normalized


def _evidence_by_id(packet: dict[str, Any]) -> dict[str, dict[str, Any]]:
    evidence = {}
    for item in packet.get("source_evidence", []):
        evidence_id = item.get("evidence_id")
        if evidence_id:
            evidence[str(evidence_id)] = item
    return evidence


def _has_placeholder(text: str | None) -> bool:
    return bool(text and _PLACEHOLDER_PATTERN.search(text))


def _all_evidence_ids_valid(evidence_ids: list[str], known_evidence: dict[str, dict[str, Any]]) -> bool:
    return all(evidence_id in known_evidence for evidence_id in evidence_ids)


def _record(packet: dict[str, Any]) -> dict[str, Any]:
    return packet["engineering_record"]


def _annotation_for(packet: dict[str, Any], field_path: str) -> FieldSupportAnnotation | None:
    return _annotation_map(packet.get("field_support_annotations", [])).get(field_path)


def _category(
    category: VerificationCategory,
    status: CategoryStatus,
    summary: str,
    *,
    findings: list[str] | None = None,
    evidence_ids: list[str] | None = None,
    affected_fields: list[str] | None = None,
    severity: Severity = Severity.INFORMATIONAL,
    confidence: str = "moderate",
    required_follow_up: list[str] | None = None,
    verifier_notes: list[str] | None = None,
) -> VerificationCheckResult:
    return VerificationCheckResult(
        category=category,
        status=status,
        summary=summary,
        findings=findings or [],
        evidence_ids=evidence_ids or [],
        affected_fields=affected_fields or [],
        severity=severity,
        confidence=confidence,
        required_follow_up=required_follow_up or [],
        verifier_notes=verifier_notes or [],
    )


def check_transcription(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    evidence = _evidence_by_id(packet)
    original = str(record.get("original_equation") or "").strip()
    normalized = str(record.get("normalized_equation") or "").strip()
    equation_evidence = [item for item in packet.get("source_evidence", []) if item.get("evidence_kind") == "equation" or item.get("evidence_text") == original]
    evidence_ids = [item.get("evidence_id") for item in equation_evidence if item.get("evidence_id")]
    if not original or _has_placeholder(original):
        return _category(
            VerificationCategory.TRANSCRIPTION,
            CategoryStatus.CONTRADICTED,
            "Equation transcription is missing or appears to contain placeholder text.",
            findings=["original_equation is empty or placeholder-like"],
            severity=Severity.CRITICAL,
            confidence="high",
            affected_fields=["original_equation"],
        )
    if normalized and _has_placeholder(normalized):
        return _category(
            VerificationCategory.TRANSCRIPTION,
            CategoryStatus.UNSUPPORTED,
            "Normalized equation text appears incomplete or placeholder-like.",
            findings=["normalized_equation is placeholder-like"],
            severity=Severity.MAJOR,
            confidence="high",
            affected_fields=["normalized_equation"],
        )
    if evidence_ids:
        return _category(
            VerificationCategory.TRANSCRIPTION,
            CategoryStatus.SUPPORTED,
            "Original equation text is present and directly anchored to equation evidence.",
            findings=["Direct equation evidence is available for the record text."],
            evidence_ids=evidence_ids,
            severity=Severity.INFORMATIONAL,
            confidence="high",
            affected_fields=["original_equation", "normalized_equation"],
        )
    if any(item.get("evidence_type") == "equation" for item in record.get("evidence", [])):
        return _category(
            VerificationCategory.TRANSCRIPTION,
            CategoryStatus.SUPPORTED_WITH_LIMITATIONS,
            "Equation evidence exists, but the packet-level equation anchor is incomplete.",
            findings=["Record evidence contains equation text, but no dedicated packet equation evidence was found."],
            evidence_ids=[item["evidence_id"] for item in record.get("evidence", []) if item.get("evidence_type") == "equation"],
            severity=Severity.MINOR,
            confidence="moderate",
            affected_fields=["original_equation"],
        )
    return _category(
        VerificationCategory.TRANSCRIPTION,
        CategoryStatus.INSUFFICIENT_INFORMATION,
        "Equation text is present, but direct transcription evidence is limited.",
        findings=["No direct equation evidence was located in the packet context."],
        evidence_ids=list(evidence.keys()),
        severity=Severity.MINOR,
        confidence="low",
        affected_fields=["original_equation"],
        required_follow_up=["Provide a cleaner equation-focused source excerpt or page image review."],
    )


def check_variable_definition(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    variables = record.get("variables", [])
    evidence = _evidence_by_id(packet)
    if not variables:
        return _category(
            VerificationCategory.VARIABLE_DEFINITION,
            CategoryStatus.INSUFFICIENT_INFORMATION,
            "No structured variable definitions are available for review.",
            severity=Severity.MINOR,
            confidence="low",
            affected_fields=["variables", "parameters"],
        )
    missing = []
    for variable in variables:
        if not variable.get("name") or (_has_placeholder(variable.get("name"))):
            missing.append(variable.get("symbol") or "<unnamed>")
    if missing:
        return _category(
            VerificationCategory.VARIABLE_DEFINITION,
            CategoryStatus.UNSUPPORTED,
            "One or more variable definitions are incomplete or placeholder-like.",
            findings=[f"Incomplete variable definitions: {', '.join(missing)}"],
            severity=Severity.MAJOR,
            confidence="high",
            affected_fields=["variables"],
            evidence_ids=list(evidence.keys()),
        )
    return _category(
        VerificationCategory.VARIABLE_DEFINITION,
        CategoryStatus.SUPPORTED_WITH_LIMITATIONS,
        "Structured variables are present, but semantic definitions still depend on source interpretation.",
        findings=[f"{len(variables)} variable definitions were found."],
        severity=Severity.MINOR,
        confidence="moderate",
        affected_fields=["variables"],
        evidence_ids=list(evidence.keys()),
    )


def check_unit(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    unit_texts = []
    for bucket in ("variables", "inputs", "outputs", "parameters"):
        for item in record.get(bucket, []):
            unit = item.get("unit")
            if isinstance(unit, dict):
                unit_texts.append(unit.get("unit_text"))
    for range_record in record.get("validity_ranges", []):
        unit = range_record.get("unit")
        if isinstance(unit, dict):
            unit_texts.append(unit.get("unit_text"))
    if not unit_texts:
        return _category(
            VerificationCategory.UNIT,
            CategoryStatus.INSUFFICIENT_INFORMATION,
            "No explicit unit text is available in the Builder record.",
            severity=Severity.MINOR,
            confidence="low",
            affected_fields=["variables", "inputs", "outputs", "validity_ranges"],
        )
    if any(not text or _has_placeholder(str(text)) for text in unit_texts):
        return _category(
            VerificationCategory.UNIT,
            CategoryStatus.UNSUPPORTED,
            "At least one unit entry is empty or placeholder-like.",
            severity=Severity.MAJOR,
            confidence="high",
            affected_fields=["unit"],
        )
    return _category(
        VerificationCategory.UNIT,
        CategoryStatus.SUPPORTED_WITH_LIMITATIONS,
        "Explicit unit text is present where stated, but completeness remains limited.",
        findings=[f"Detected {len(unit_texts)} explicit unit entries."],
        severity=Severity.MINOR,
        confidence="moderate",
        affected_fields=["unit"],
    )


def check_dimensional(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    has_units = any(item.get("unit") for bucket in ("variables", "inputs", "outputs", "parameters") for item in record.get(bucket, []))
    if not has_units:
        return _category(
            VerificationCategory.DIMENSIONAL,
            CategoryStatus.NOT_CHECKED,
            "Dimensional consistency was not checked because explicit units are largely absent.",
            severity=Severity.INFORMATIONAL,
            confidence="low",
            affected_fields=["unit"],
        )
    return _category(
        VerificationCategory.DIMENSIONAL,
        CategoryStatus.SUPPORTED_WITH_LIMITATIONS,
        "No obvious dimensional inconsistency was detected in the explicit unit text, but full symbolic analysis is out of scope.",
        severity=Severity.MINOR,
        confidence="low",
        affected_fields=["unit"],
    )


def _condition_bucket_check(packet: dict[str, Any], bucket: str, category: VerificationCategory, label: str) -> VerificationCheckResult:
    record = _record(packet)
    conditions = record.get(bucket, [])
    if not conditions:
        return _category(
            category,
            CategoryStatus.INSUFFICIENT_INFORMATION,
            f"No {label.replace('_', ' ')} information is documented in the Builder record.",
            severity=Severity.MINOR,
            confidence="low",
            affected_fields=[bucket],
        )
    bad = [item.get("description", "") for item in conditions if not item.get("evidence")]
    if bad:
        return _category(
            category,
            CategoryStatus.UNSUPPORTED,
            f"Some {label.replace('_', ' ')} entries lack supporting evidence.",
            findings=bad,
            severity=Severity.MAJOR,
            confidence="high",
            affected_fields=[bucket],
        )
    return _category(
        category,
        CategoryStatus.SUPPORTED,
        f"{label.replace('_', ' ').capitalize()} entries are present with evidence references.",
        findings=[item.get("description", "") for item in conditions],
        evidence_ids=sorted({evidence_id for item in conditions for evidence_id in item.get("evidence", [])}),
        severity=Severity.INFORMATIONAL,
        confidence="moderate",
        affected_fields=[bucket],
    )


def check_material_applicability(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    materials = list(record.get("applicable_materials", []) or packet.get("applicable_materials", []))
    evidence = _evidence_by_id(packet)
    if not materials:
        return _category(
            VerificationCategory.MATERIAL_APPLICABILITY,
            CategoryStatus.INSUFFICIENT_INFORMATION,
            "No material applicability claim is documented by the Builder.",
            severity=Severity.MINOR,
            confidence="low",
            affected_fields=["applicable_materials"],
        )
    joined_evidence = " ".join(item.get("evidence_text", "") for item in evidence.values()).lower()
    unsupported = [material for material in materials if material.lower() not in joined_evidence]
    annotation = _annotation_for(packet, "applicable_materials")
    if unsupported or annotation is None:
        return _category(
            VerificationCategory.MATERIAL_APPLICABILITY,
            CategoryStatus.UNSUPPORTED,
            "Material applicability is claimed without direct packet support.",
            findings=[f"Unsupported material claim: {material}" for material in unsupported or materials],
            severity=Severity.MAJOR,
            confidence="moderate",
            affected_fields=["applicable_materials"],
            evidence_ids=list(evidence.keys()),
            required_follow_up=["Provide direct evidence for the material scope or remove the claim."],
        )
    return _category(
        VerificationCategory.MATERIAL_APPLICABILITY,
        CategoryStatus.SUPPORTED_WITH_LIMITATIONS if annotation.label == "inferred" else CategoryStatus.SUPPORTED,
        "Material applicability claim is traceable to packet evidence.",
        findings=materials,
        severity=Severity.MINOR if annotation.label == "inferred" else Severity.INFORMATIONAL,
        confidence="moderate",
        evidence_ids=annotation.supporting_evidence_ids,
        affected_fields=["applicable_materials"],
    )


def check_regime_applicability(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    regimes = list(record.get("applicable_regimes", []) or packet.get("applicable_regimes", []))
    evidence = _evidence_by_id(packet)
    annotation = _annotation_for(packet, "applicable_regimes")
    if not regimes:
        return _category(
            VerificationCategory.REGIME_APPLICABILITY,
            CategoryStatus.INSUFFICIENT_INFORMATION,
            "No explicit regime applicability claim is documented by the Builder.",
            severity=Severity.MINOR,
            confidence="low",
            affected_fields=["applicable_regimes"],
        )
    if annotation is None or not _all_evidence_ids_valid(annotation.supporting_evidence_ids, evidence):
        return _category(
            VerificationCategory.REGIME_APPLICABILITY,
            CategoryStatus.UNSUPPORTED,
            "Regime applicability is claimed without valid supporting annotation evidence.",
            findings=regimes,
            severity=Severity.MAJOR,
            confidence="moderate",
            affected_fields=["applicable_regimes"],
        )
    status = CategoryStatus.SUPPORTED_WITH_LIMITATIONS if annotation.label == "inferred" else CategoryStatus.SUPPORTED
    return _category(
        VerificationCategory.REGIME_APPLICABILITY,
        status,
        "Regime applicability claim is traceable to packet evidence.",
        findings=regimes,
        severity=Severity.MINOR if status == CategoryStatus.SUPPORTED_WITH_LIMITATIONS else Severity.INFORMATIONAL,
        confidence="moderate",
        evidence_ids=annotation.supporting_evidence_ids,
        affected_fields=["applicable_regimes"],
    )


def check_validity_range(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    ranges = record.get("validity_ranges", [])
    if not ranges:
        return _category(
            VerificationCategory.VALIDITY_RANGE,
            CategoryStatus.INSUFFICIENT_INFORMATION,
            "No explicit validity range is documented by the Builder.",
            severity=Severity.MINOR,
            confidence="low",
            affected_fields=["validity_ranges"],
        )
    failures = []
    referenced_evidence = []
    for index, range_record in enumerate(ranges):
        lower = range_record.get("lower_bound")
        upper = range_record.get("upper_bound")
        if lower is not None and upper is not None and lower > upper:
            failures.append(f"validity_ranges[{index}] has lower_bound > upper_bound")
        source_evidence = range_record.get("source_evidence", [])
        if not source_evidence:
            failures.append(f"validity_ranges[{index}] lacks source evidence")
        referenced_evidence.extend(source_evidence)
    if failures:
        return _category(
            VerificationCategory.VALIDITY_RANGE,
            CategoryStatus.UNSUPPORTED,
            "One or more validity-range claims are structurally unsupported.",
            findings=failures,
            severity=Severity.MAJOR,
            confidence="high",
            affected_fields=["validity_ranges"],
            evidence_ids=referenced_evidence,
        )
    return _category(
        VerificationCategory.VALIDITY_RANGE,
        CategoryStatus.SUPPORTED_WITH_LIMITATIONS,
        "Validity ranges are present with source evidence, but broader scientific confirmation remains out of scope.",
        severity=Severity.MINOR,
        confidence="moderate",
        affected_fields=["validity_ranges"],
        evidence_ids=referenced_evidence,
    )


def check_invalidity(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    invalidity_conditions = record.get("invalidity_conditions", [])
    if not invalidity_conditions:
        return _category(
            VerificationCategory.INVALIDITY,
            CategoryStatus.INSUFFICIENT_INFORMATION,
            "The Builder record does not identify unsupported regimes or invalidity conditions.",
            severity=Severity.MINOR,
            confidence="low",
            affected_fields=["invalidity_conditions"],
            required_follow_up=["Document known unsupported regimes or state that they remain unknown."],
        )
    return _condition_bucket_check(packet, "invalidity_conditions", VerificationCategory.INVALIDITY, "invalidity_conditions")


def check_implementation(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    steps = list(record.get("implementation_procedure", []) or packet.get("implementation_guidance", []))
    if not steps:
        return _category(
            VerificationCategory.IMPLEMENTATION,
            CategoryStatus.INSUFFICIENT_INFORMATION,
            "No implementation guidance is available for review.",
            severity=Severity.MINOR,
            confidence="low",
            affected_fields=["implementation_procedure"],
        )
    orders = [step.get("order") for step in steps]
    failures = []
    if orders != sorted(orders):
        failures.append("implementation steps are out of order")
    if len(set(orders)) != len(orders):
        failures.append("implementation step order values are not unique")
    if any(not step.get("required_inputs") for step in steps):
        failures.append("one or more implementation steps are missing required_inputs")
    if any(_has_placeholder(step.get("instruction")) for step in steps):
        failures.append("implementation instructions contain placeholder text")
    if failures:
        return _category(
            VerificationCategory.IMPLEMENTATION,
            CategoryStatus.UNSUPPORTED,
            "Implementation guidance is incomplete or inconsistent with deterministic requirements.",
            findings=failures,
            severity=Severity.MAJOR,
            confidence="high",
            affected_fields=["implementation_procedure"],
        )
    return _category(
        VerificationCategory.IMPLEMENTATION,
        CategoryStatus.SUPPORTED_WITH_LIMITATIONS,
        "Implementation guidance is structured and ordered, but remains non-authoritative and partly inferred.",
        findings=[step.get("instruction", "") for step in steps],
        evidence_ids=sorted({evidence_id for step in steps for evidence_id in step.get("supporting_evidence", [])}),
        severity=Severity.MINOR,
        confidence="moderate",
        affected_fields=["implementation_procedure"],
    )


def check_numerical(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    concerns = record.get("numerical_considerations", [])
    calibration = record.get("calibration_requirements", [])
    if concerns or calibration:
        return _category(
            VerificationCategory.NUMERICAL,
            CategoryStatus.SUPPORTED_WITH_LIMITATIONS,
            "The record acknowledges numerical or calibration considerations.",
            findings=[*concerns, *calibration],
            severity=Severity.MINOR,
            confidence="moderate",
            affected_fields=["numerical_considerations", "calibration_requirements"],
        )
    if "/" in str(record.get("normalized_equation") or "") and not concerns:
        return _category(
            VerificationCategory.NUMERICAL,
            CategoryStatus.INSUFFICIENT_INFORMATION,
            "The equation contains division-like structure, but no numerical caveats are documented.",
            severity=Severity.MINOR,
            confidence="low",
            affected_fields=["numerical_considerations"],
            required_follow_up=["Add numerical stability or singularity notes if relevant."],
        )
    return _category(
        VerificationCategory.NUMERICAL,
        CategoryStatus.INSUFFICIENT_INFORMATION,
        "No explicit numerical concerns or calibration requirements are documented.",
        severity=Severity.MINOR,
        confidence="low",
        affected_fields=["numerical_considerations", "calibration_requirements"],
    )


def check_evidence(packet: dict[str, Any]) -> VerificationCheckResult:
    record = _record(packet)
    evidence = _evidence_by_id(packet)
    findings = []
    failures = []
    provenance = record.get("provenance", {})
    if not provenance.get("paper_id") or not provenance.get("source_file"):
        failures.append("record provenance is incomplete")
    if record.get("verification_status") not in {"unverified", None}:
        failures.append("Builder record carries an unsupported non-unverified verification_status")
    for assumption in record.get("assumptions", []):
        if not assumption.get("evidence"):
            failures.append(f"Assumption lacks evidence: {assumption.get('description', '')}")
    for field_name in ("purpose", "physical_meaning"):
        value = record.get(field_name)
        if value:
            annotation = _annotation_for(packet, field_name)
            if annotation is None or not _all_evidence_ids_valid(annotation.supporting_evidence_ids, evidence):
                failures.append(f"{field_name} lacks valid supporting annotation evidence")
            else:
                findings.append(f"{field_name} is linked to {len(annotation.supporting_evidence_ids)} evidence item(s)")
    if failures:
        return _category(
            VerificationCategory.EVIDENCE,
            CategoryStatus.UNSUPPORTED,
            "One or more major claims are not fully traceable to evidence.",
            findings=failures,
            severity=Severity.MAJOR,
            confidence="high",
            affected_fields=["evidence", "field_support_annotations"],
            evidence_ids=list(evidence.keys()),
        )
    if not evidence:
        return _category(
            VerificationCategory.EVIDENCE,
            CategoryStatus.UNSUPPORTED,
            "No evidence objects are available for verification.",
            severity=Severity.CRITICAL,
            confidence="high",
            affected_fields=["evidence"],
        )
    return _category(
        VerificationCategory.EVIDENCE,
        CategoryStatus.SUPPORTED_WITH_LIMITATIONS,
        "Major reviewed claims are traceable to evidence, but completeness remains limited.",
        findings=findings or ["Record evidence objects are present and linked to reviewed claims."],
        severity=Severity.MINOR,
        confidence="moderate",
        affected_fields=["evidence"],
        evidence_ids=list(evidence.keys()),
    )


def check_inference(packet: dict[str, Any]) -> VerificationCheckResult:
    evidence = _evidence_by_id(packet)
    annotations = [
        item if isinstance(item, FieldSupportAnnotation) else FieldSupportAnnotation(**item)
        for item in packet.get("field_support_annotations", [])
    ]
    if not annotations:
        return _category(
            VerificationCategory.INFERENCE,
            CategoryStatus.NOT_APPLICABLE,
            "No field-support annotations were supplied for inference review.",
            severity=Severity.INFORMATIONAL,
            confidence="low",
        )
    failures = []
    findings = []
    for item in annotations:
        if item.label == "inferred":
            if not item.rationale or not item.supporting_evidence_ids or not item.confidence or not item.warning:
                failures.append(f"{item.field_path} inference metadata is incomplete")
            elif not _all_evidence_ids_valid(item.supporting_evidence_ids, evidence):
                failures.append(f"{item.field_path} references unknown evidence")
            else:
                findings.append(f"{item.field_path} inference includes rationale and evidence.")
    if failures:
        return _category(
            VerificationCategory.INFERENCE,
            CategoryStatus.UNSUPPORTED,
            "One or more inferred Builder claims are insufficiently justified.",
            findings=failures,
            severity=Severity.MAJOR,
            confidence="high",
            affected_fields=[item.field_path for item in annotations if item.label == "inferred"],
            evidence_ids=list(evidence.keys()),
            required_follow_up=["Add explicit rationale, evidence, confidence, and warning metadata to inferred claims."],
        )
    if findings:
        return _category(
            VerificationCategory.INFERENCE,
            CategoryStatus.SUPPORTED_WITH_LIMITATIONS,
            "Inferred claims are explicitly labeled and justified, but still require cautious downstream use.",
            findings=findings,
            severity=Severity.MINOR,
            confidence="moderate",
            affected_fields=[item.field_path for item in annotations if item.label == "inferred"],
            evidence_ids=list(evidence.keys()),
        )
    return _category(
        VerificationCategory.INFERENCE,
        CategoryStatus.NOT_APPLICABLE,
        "No inferred claims were supplied for review.",
        severity=Severity.INFORMATIONAL,
        confidence="low",
    )


def collect_deterministic_failures(packet: dict[str, Any]) -> list[str]:
    record = _record(packet)
    failures = []
    if packet.get("update_proposal", {}).get("operation") != "ADD_RECORD":
        failures.append("proposal operation is not ADD_RECORD")
    if record.get("verification_status") not in {"unverified", None}:
        failures.append("record carries unsupported non-unverified verification_status")
    provenance = record.get("provenance", {})
    if not provenance.get("paper_id") or not provenance.get("source_file"):
        failures.append("provenance is incomplete")
    evidence_ids = [item.get("evidence_id") for item in packet.get("source_evidence", []) if item.get("evidence_id")]
    if len(evidence_ids) != len(set(evidence_ids)):
        failures.append("duplicate evidence references detected")
    for index, range_record in enumerate(record.get("validity_ranges", [])):
        lower = range_record.get("lower_bound")
        upper = range_record.get("upper_bound")
        if lower is not None and upper is not None and lower > upper:
            failures.append(f"validity_ranges[{index}] has reversed bounds")
        unit = range_record.get("unit")
        if isinstance(unit, dict) and not unit.get("unit_text"):
            failures.append(f"validity_ranges[{index}] has missing unit_text")
    steps = record.get("implementation_procedure", [])
    orders = [step.get("order") for step in steps]
    if orders and (orders != sorted(orders) or len(orders) != len(set(orders))):
        failures.append("implementation procedure ordering is invalid")
    for step in steps:
        if not step.get("required_inputs"):
            failures.append("implementation step is missing required_inputs")
            break
    for raw_annotation in packet.get("field_support_annotations", []):
        annotation = raw_annotation if isinstance(raw_annotation, FieldSupportAnnotation) else FieldSupportAnnotation(**raw_annotation)
        if annotation.label == "inferred" and (not annotation.rationale or not annotation.supporting_evidence_ids):
            failures.append(f"inferred annotation for {annotation.field_path} is incomplete")
    if _has_placeholder(str(record.get("purpose") or "")):
        failures.append("purpose contains placeholder text")
    if _has_placeholder(str(record.get("physical_meaning") or "")):
        failures.append("physical_meaning contains placeholder text")
    return failures


def run_deterministic_checks(packet: dict[str, Any]) -> tuple[list[VerificationCheckResult], list[str]]:
    results = [
        check_transcription(packet),
        check_variable_definition(packet),
        check_unit(packet),
        check_dimensional(packet),
        _condition_bucket_check(packet, "assumptions", VerificationCategory.ASSUMPTION, "assumptions"),
        _condition_bucket_check(packet, "initial_conditions", VerificationCategory.INITIAL_CONDITION, "initial_conditions"),
        _condition_bucket_check(packet, "boundary_conditions", VerificationCategory.BOUNDARY_CONDITION, "boundary_conditions"),
        check_material_applicability(packet),
        check_regime_applicability(packet),
        check_validity_range(packet),
        check_invalidity(packet),
        check_implementation(packet),
        check_numerical(packet),
        check_evidence(packet),
        check_inference(packet),
    ]
    return results, collect_deterministic_failures(packet)
