"""Deterministic evidence repair logic for the Phase 3B5 pilot candidates."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

from .models import (
    CandidateReadinessAssessment,
    EvidenceRepairPacket,
    ReadinessOutcome,
    RepairStatus,
    RepairedEngineeringKnowledgeRecord,
    SourceArtifactReference,
    SupportAnnotation,
    SupportLabel,
)
from .source_loader import make_source_reference, stable_id


def _annotation(
    field_path: str,
    label: SupportLabel,
    bundle: dict[str, Any],
    text: str | None = None,
    evidence_ids: list[str] | None = None,
    rationale: str | None = None,
    warning: str | None = None,
    page: int | None = None,
) -> SupportAnnotation:
    catalog = bundle["catalog"]
    return SupportAnnotation(
        field_path=field_path,
        label=label,
        evidence_ids=evidence_ids or [],
        paper_id=catalog["paper_id"],
        page=page or (catalog["pages"][0] if catalog["pages"] else None),
        section_id=catalog["section_ids"][0] if catalog["section_ids"] else None,
        section_name=catalog["section_names"][0] if catalog["section_names"] else None,
        source_artifact=catalog["verified_artifact"].as_posix(),
        supporting_text=text if label in {SupportLabel.DIRECT, SupportLabel.PARAPHRASED} else None,
        bounded_excerpt=text if label in {SupportLabel.DIRECT, SupportLabel.PARAPHRASED} else None,
        rationale=rationale,
        confidence="moderate" if label == SupportLabel.INFERRED else None,
        warning=warning,
    )


def build_repair_packet(bundle: dict[str, Any]) -> EvidenceRepairPacket:
    catalog = bundle["catalog"]
    record = bundle["record"]
    controller = bundle["controller_decision"]
    review_packet = bundle["review_packet"]
    direct = catalog["direct_texts"]
    packet_id = stable_id("repair_packet", [catalog["record_id"], catalog["builder_proposal_id"]])
    source_evidence = [
        SourceArtifactReference(**make_source_reference(bundle, "original_paper_text", direct["importance"])),
        SourceArtifactReference(**make_source_reference(bundle, "original_paper_text", direct["equation"])),
    ]
    if "application" in direct:
        source_evidence.append(SourceArtifactReference(**make_source_reference(bundle, "original_paper_text", direct["application"])))
    return EvidenceRepairPacket(
        repair_packet_id=packet_id,
        candidate_record_id=record["record_id"],
        candidate_name=record["name"],
        source_record_id=record["record_id"],
        source_proposal_id=catalog["builder_proposal_id"],
        source_verification_result_id=catalog["verification_result_id"],
        source_controller_decision_id=controller["decision_id"],
        source_review_packet=catalog["review_packet_path"],
        paper_id=catalog["paper_id"],
        source_file=catalog["source_file"],
        pages=catalog["pages"],
        section_ids=catalog["section_ids"],
        section_names=catalog["section_names"],
        chunk_ids=catalog["chunk_ids"],
        equation_ids=catalog["equation_ids"],
        page_image_references=bundle["page_image_references"],
        current_record=deepcopy(record),
        current_findings=list(controller.get("reasoning_details", [])),
        blocking_gaps=[item.get("detail", str(item)) for item in review_packet.get("blocking_gaps", [])],
        non_blocking_gaps=[item.get("detail", str(item)) for item in review_packet.get("non_blocking_limitations", [])],
        source_evidence=source_evidence,
        source_variable_definitions=source_evidence,
        source_assumptions=source_evidence,
        source_applicability_statements=source_evidence,
        source_invalidity_statements=[
            SourceArtifactReference(**make_source_reference(bundle, "original_paper_text", direct["invalidity"]))
        ]
        if "invalidity" in direct
        else [],
        source_implementation_statements=[
            SourceArtifactReference(**make_source_reference(bundle, "original_paper_text", direct["application"]))
        ]
        if "application" in direct
        else [],
    )


def _repair_recoil(bundle: dict[str, Any]) -> tuple[dict[str, Any], list[SupportAnnotation], list[str], list[str]]:
    record = deepcopy(bundle["record"])
    record["variables"] = [
        {"name": "surface temperature", "symbol": "T", "description": "Surface-particle temperature", "unit": None},
        {"name": "boiling temperature", "symbol": "T_v", "description": "Material boiling temperature", "unit": None},
        {"name": "ambient pressure", "symbol": "P_a", "description": "Ambient pressure", "unit": None},
        {"name": "enthalpy of evaporation", "symbol": "H_v", "description": "Enthalpy of evaporation", "unit": None},
        {"name": "molar weight", "symbol": "M_m", "description": "Molar weight", "unit": None},
        {"name": "molar gas constant", "symbol": "R", "description": "Molar gas constant", "unit": None},
    ]
    record["purpose"] = "Compute the temperature-dependent recoil-pressure term used in the LPBF SPH simulation."
    record["physical_meaning"] = "Represents recoil pressure induced by evaporation at the melt-pool surface."
    record["assumptions"] = [
        {"condition_type": "assumption", "description": "The term acts on SPH particles located on the melt-pool surface."},
        {"condition_type": "assumption", "description": "The recoil pressure is induced by evaporation occurring at the melt-pool surface."},
    ]
    record["applicable_materials"] = ["Inconel 718 test case context on page 3"]
    record["implementation_procedure"] = [
        {"order": 1, "instruction": "Collect T and source-scoped constants P_a, H_v, M_m, R, and T_v."},
        {"order": 2, "instruction": "Evaluate the exponential recoil-pressure expression exactly as written."},
        {"order": 3, "instruction": "Apply the resulting recoil-pressure term on melt-pool surface SPH particles."},
    ]
    record["numerical_considerations"] = ["No explicit units are stated on the cited source page; preserve source-scoped usage only."]
    annotations = [
        _annotation("purpose", SupportLabel.PARAPHRASED, bundle, bundle["catalog"]["direct_texts"]["importance"], bundle["record"]["evidence_ids"] if "evidence_ids" in bundle["record"] else []),
        _annotation("physical_meaning", SupportLabel.PARAPHRASED, bundle, bundle["catalog"]["direct_texts"]["importance"]),
        _annotation("variables", SupportLabel.DIRECT, bundle, bundle["catalog"]["direct_texts"]["equation"]),
        _annotation("assumptions", SupportLabel.DIRECT, bundle, bundle["catalog"]["direct_texts"]["application"]),
        _annotation(
            "implementation_procedure",
            SupportLabel.INFERRED,
            bundle,
            evidence_ids=["ev_f44043f627b9", "ev_11f4afc97513"],
            rationale="The paper states where the term acts and names the required constants; the ordered application steps are assembled conservatively from those statements.",
            warning="Implementation sequence is inferred from adjacent direct statements and requires human confirmation.",
        ),
        _annotation("applicable_materials", SupportLabel.DIRECT, bundle, "The test case studied here pertains to a single-track laser powder bed fusion of Inconel 718.", page=3),
    ]
    unresolved = [
        "units",
        "validity_ranges",
        "invalidity_conditions",
        "boundary_conditions",
        "initial_conditions",
    ]
    rejected = [
        "Did not infer operating temperature range from the exponential form alone.",
        "Did not assign units absent direct source support on the cited page.",
    ]
    return record, annotations, unresolved, rejected


def _repair_absorptivity(bundle: dict[str, Any]) -> tuple[dict[str, Any], list[SupportAnnotation], list[str], list[str]]:
    record = deepcopy(bundle["record"])
    record["variables"] = [
        {"name": "effective absorptivity", "symbol": "A_e", "description": "Effective absorptivity used as the thermal-model input absorptivity.", "unit": None},
        {"name": "minimum absorptivity in transition regime", "symbol": "A_m", "description": "Minimum absorptivity measured in the transition regime.", "unit": None},
        {"name": "normalized enthalpy at minimum absorptivity", "symbol": "\\tilde{h}_{A_m}", "description": "Normalized enthalpy when absorptivity equals A_m.", "unit": None},
        {"name": "normalized thermal diffusion length", "symbol": "L^*_{th}", "description": "Normalized thermal diffusion length.", "unit": None},
        {"name": "laser power", "symbol": "P", "description": "Laser power.", "unit": {"unit_text": "W"}},
        {"name": "scanning speed", "symbol": "u", "description": "Scanning speed.", "unit": {"unit_text": "mm/s"}},
    ]
    record["purpose"] = "Compute process-conditions-dependent effective laser absorptivity for the analytical LPBF thermal model."
    record["physical_meaning"] = "Represents the change of laser absorptivity across transition-mode and keyhole melting regimes."
    record["assumptions"] = [
        {"condition_type": "assumption", "description": "Scaling-law empirical absorptivity relation derived from prior measurements and curve fitting."},
        {"condition_type": "assumption", "description": "This paper focuses on transition-mode and keyhole-mode applicability."},
    ]
    record["applicable_materials"] = [
        "Ti6Al4V validation material",
        "Model provenance cites measurements from Ti6Al4V, 316L stainless steel, and Inconel 625",
    ]
    record["applicable_regimes"] = ["transition-mode LPBF", "keyhole-mode LPBF"]
    record["invalidity_conditions"] = [
        {
            "condition_type": "invalidity_condition",
            "description": "The downstream thermal-model depth predictions degrade in the keyhole regime because the point moving heat source model omits thermal convection.",
        }
    ]
    record["implementation_procedure"] = [
        {"order": 1, "instruction": "Collect process conditions and the source-scoped material properties required to evaluate \\tilde{h}_{A_m} and L^*_{th}."},
        {"order": 2, "instruction": "Evaluate the absorptivity expression exactly as written to obtain A_e."},
        {"order": 3, "instruction": "Use A_e as the input absorptivity for the analytical thermal model."},
    ]
    annotations = [
        _annotation("purpose", SupportLabel.PARAPHRASED, bundle, bundle["catalog"]["direct_texts"]["implementation"]),
        _annotation("physical_meaning", SupportLabel.DIRECT, bundle, "This model captures the change of laser absorptivity in the transition-mode regime and keyhole melting regime [20].", page=3),
        _annotation("variables", SupportLabel.DIRECT, bundle, "where, Ae represents the effective absorptivity, which will be used as the input absorptivity for the thermal model. ... P is the laser power, u is the scanning speed", page=3),
        _annotation("applicable_materials", SupportLabel.DIRECT, bundle, "including Ti6Al4V, 316L stainless steel, and Inconel 625", page=3),
        _annotation("applicable_regimes", SupportLabel.DIRECT, bundle, "This paper focuses on the laser absorptivity in the transition mode and keyhole mode.", page=2),
        _annotation("invalidity_conditions", SupportLabel.PARAPHRASED, bundle, bundle["catalog"]["direct_texts"]["invalidity"], page=5),
    ]
    annotations.append(
        _annotation(
            "implementation_procedure",
            SupportLabel.INFERRED,
            bundle,
            evidence_ids=["ev_a4969e8ea104", "ev_831307e922f5"],
            rationale="The paper explicitly states that A_e is computed first and then supplied to the thermal model; the ordered steps only make that dependency explicit.",
            warning="Implementation sequence is inferred from direct dependencies and requires human confirmation.",
        )
    )
    unresolved = ["boundary_conditions", "initial_conditions", "explicit coefficient units", "full validity_ranges"]
    rejected = [
        "Did not infer beam-radius units because the cited equation page does not state them explicitly.",
        "Did not convert keyhole-threshold discussion into a universal validity bound for the absorptivity model itself.",
    ]
    return record, annotations, unresolved, rejected


def _repair_porosity(bundle: dict[str, Any]) -> tuple[dict[str, Any], list[SupportAnnotation], list[str], list[str]]:
    record = deepcopy(bundle["record"])
    record["variables"] = [
        {"name": "coded scanning speed", "symbol": "X_1", "description": "Coded scanning speed.", "unit": None},
        {"name": "coded laser power", "symbol": "X_2", "description": "Coded laser power.", "unit": None},
        {"name": "coded hatch distance", "symbol": "X_3", "description": "Coded hatch distance.", "unit": None},
        {"name": "porosity", "symbol": "P", "description": "Predicted LPBF porosity.", "unit": None},
    ]
    record["purpose"] = "Estimate porosity from coded LPBF process parameters within the paper's response-surface design."
    record["physical_meaning"] = "Represents a second-order empirical response surface for process-parameter influence on porosity."
    record["assumptions"] = [
        {"condition_type": "assumption", "description": "Second-order polynomial response surface."},
        {"condition_type": "assumption", "description": "Coefficients are fitted by ordinary least squares."},
    ]
    record["applicable_materials"] = ["commercially pure titanium grade 1 powder"]
    record["applicable_regimes"] = ["small cubical LPBF samples", "process-window optimization for low porosity"]
    record["invalidity_conditions"] = [
        {
            "condition_type": "invalidity_condition",
            "description": "The paper reports that the response surface does not fully describe very high porosity and requires further validation for larger or more complex parts.",
        }
    ]
    record["implementation_procedure"] = [
        {"order": 1, "instruction": "Map physical process settings to the coded variables X1, X2, and X3 using the source experiment design."},
        {"order": 2, "instruction": "Evaluate the second-order polynomial with the fitted coefficients."},
        {"order": 3, "instruction": "Treat the result as a source-scoped interpolation aid for low-porosity optimization, not a general extrapolation model."},
    ]
    annotations = [
        _annotation("purpose", SupportLabel.PARAPHRASED, bundle, bundle["catalog"]["direct_texts"]["importance"], page=1),
        _annotation("physical_meaning", SupportLabel.DIRECT, bundle, bundle["catalog"]["direct_texts"]["equation"], page=3),
        _annotation("variables", SupportLabel.DIRECT, bundle, bundle["catalog"]["direct_texts"]["application"], page=3),
        _annotation("applicable_materials", SupportLabel.DIRECT, bundle, "LPBF printing of CP titanium grade 1 powder", page=1),
        _annotation("applicable_regimes", SupportLabel.PARAPHRASED, bundle, "validated mainly for small cubical samples", page=17),
        _annotation("invalidity_conditions", SupportLabel.PARAPHRASED, bundle, bundle["catalog"]["direct_texts"]["invalidity"], page=6),
    ]
    annotations.append(
        _annotation(
            "implementation_procedure",
            SupportLabel.INFERRED,
            bundle,
            evidence_ids=["ev_40b103253c82", "ev_870b7acdd7ff", "ev_ebb0fa7f4806"],
            rationale="The paper states the coded-variable assignments and OLS basis; the ordered procedure only expresses the necessary execution order.",
            warning="Implementation sequence is inferred from direct source dependencies and requires human confirmation.",
        )
    )
    unresolved = ["physical parameter ranges", "units for coded variables", "boundary_conditions", "initial_conditions"]
    rejected = [
        "Did not infer physical parameter ranges from uncited tables outside the repaired evidence set.",
        "Did not present the response surface as suitable for extrapolation beyond the validated sample context.",
    ]
    return record, annotations, unresolved, rejected


def _summarize_labels(annotations: list[SupportAnnotation]) -> dict[str, int]:
    counts = {label.value: 0 for label in SupportLabel}
    for annotation in annotations:
        counts[annotation.label.value] += 1
    return counts


def build_repaired_record(bundle: dict[str, Any], packet: EvidenceRepairPacket) -> RepairedEngineeringKnowledgeRecord:
    candidate_key = bundle["candidate_key"]
    if candidate_key == "temperature_dependent_recoil_pressure":
        repaired_record, annotations, unresolved, rejected = _repair_recoil(bundle)
    elif candidate_key == "effective_absorptivity_model":
        repaired_record, annotations, unresolved, rejected = _repair_absorptivity(bundle)
    else:
        repaired_record, annotations, unresolved, rejected = _repair_porosity(bundle)
    direct_annotations = [item for item in annotations if item.label == SupportLabel.DIRECT]
    paraphrased_annotations = [item for item in annotations if item.label == SupportLabel.PARAPHRASED]
    inferred_annotations = [item for item in annotations if item.label == SupportLabel.INFERRED]
    repaired_fields = [item.field_path for item in annotations]
    unchanged_fields = sorted(
        field_name
        for field_name in bundle["record"].keys()
        if field_name not in {"purpose", "physical_meaning", "variables", "assumptions", "applicable_materials", "applicable_regimes", "implementation_procedure", "invalidity_conditions", "numerical_considerations"}
    )
    return RepairedEngineeringKnowledgeRecord(
        repaired_record_id=stable_id("repaired_record", [packet.candidate_record_id, packet.repair_packet_id]),
        source_record_id=packet.source_record_id,
        repair_packet_id=packet.repair_packet_id,
        repair_status=RepairStatus.PARTIALLY_REPAIRED if unresolved else RepairStatus.READY_FOR_HUMAN_REVIEW,
        repaired_record=repaired_record,
        current_record=deepcopy(bundle["record"]),
        repaired_fields=repaired_fields,
        unchanged_fields=unchanged_fields,
        unresolved_fields=unresolved,
        direct_support_annotations=direct_annotations,
        paraphrased_support_annotations=paraphrased_annotations,
        inferred_support_annotations=inferred_annotations,
        rejected_inferences=rejected,
        evidence_strength_summary=_summarize_labels(annotations),
        blocking_gaps_remaining=unresolved,
    )


def build_readiness_assessment(bundle: dict[str, Any], repaired: RepairedEngineeringKnowledgeRecord) -> CandidateReadinessAssessment:
    candidate_key = bundle["candidate_key"]
    if candidate_key == "temperature_dependent_recoil_pressure":
        units = SupportLabel.UNKNOWN
        material = SupportLabel.DIRECT
        ranges = SupportLabel.UNKNOWN
    elif candidate_key == "effective_absorptivity_model":
        units = SupportLabel.PARAPHRASED
        material = SupportLabel.DIRECT
        ranges = SupportLabel.UNKNOWN
    else:
        units = SupportLabel.UNKNOWN
        material = SupportLabel.DIRECT
        ranges = SupportLabel.UNKNOWN
    return CandidateReadinessAssessment(
        candidate_record_id=bundle["record"]["record_id"],
        candidate_name=bundle["record"]["name"],
        equation_transcription=SupportLabel.DIRECT,
        variable_definitions=SupportLabel.DIRECT,
        units=units,
        inputs_outputs=SupportLabel.DIRECT,
        assumptions=SupportLabel.DIRECT,
        initial_conditions=SupportLabel.UNKNOWN,
        boundary_conditions=SupportLabel.UNKNOWN,
        material_applicability=material,
        process_regime_applicability=SupportLabel.DIRECT if candidate_key != "temperature_dependent_recoil_pressure" else SupportLabel.PARAPHRASED,
        validity_ranges=ranges,
        invalidity_conditions=SupportLabel.PARAPHRASED if candidate_key != "temperature_dependent_recoil_pressure" else SupportLabel.UNKNOWN,
        implementation_procedure=SupportLabel.INFERRED,
        evidence_completeness=SupportLabel.PARAPHRASED,
        provenance_completeness=SupportLabel.DIRECT,
        verification_completeness=SupportLabel.DIRECT,
        blocking_gaps_before=list(bundle["controller_decision"].get("reasoning_details", [])),
        blocking_gaps_after=list(repaired.blocking_gaps_remaining),
        non_blocking_gaps_after=list(repaired.rejected_inferences),
        readiness_outcome=ReadinessOutcome.PARTIALLY_REPAIRED if repaired.unresolved_fields else ReadinessOutcome.READY_FOR_HUMAN_REVIEW,
    )
