"""Implementation proposal planning logic."""

from __future__ import annotations

import hashlib
import json
from typing import Any

from src.engineering_knowledge import model_to_dict

from .bundle_interpretation import implementation_statements, ordered_implementation_steps, validation_checks
from .comparison import alternative_models
from .constants import (
    RECOMMENDATION_MORE_INFORMATION_REQUIRED,
    RECOMMENDATION_NO_APPROVED_MODEL,
    RECOMMENDATION_NOT_A_MEASUREMENT_METHOD,
)
from .missing_information import identify_missing_required_inputs, known_input_records
from .output_models import EngineeringImplementationProposal, generate_proposal_id


def _signature(payload: Any) -> str:
    serialized = json.dumps(payload, ensure_ascii=True, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def _bundle_lookup(retrieval_result: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {bundle["bundle_id"]: bundle for bundle in retrieval_result.get("support_bundles", [])}


def _operating_condition_applicability(engineering_query: dict[str, Any], bundle: dict[str, Any]) -> list[dict[str, Any]]:
    if engineering_query.get("known_operating_conditions"):
        return list(engineering_query.get("known_operating_conditions", []))
    return list(bundle.get("validity_ranges", []))


def _questions_for_user(intent: dict[str, Any], missing_required_inputs: list[dict[str, Any]], recommendation_state: str) -> list[str]:
    questions: list[str] = []
    for item in missing_required_inputs:
        questions.append(f"Can you supply or justify the value for {item['label']}?")
    if intent.get("measurement_requested"):
        questions.append("Are you asking for an experimental measurement procedure rather than a predictive model?")
    if recommendation_state == RECOMMENDATION_MORE_INFORMATION_REQUIRED:
        questions.append("Can you provide additional operating conditions, boundary conditions, or applicability constraints?")
    if recommendation_state == RECOMMENDATION_NO_APPROVED_MODEL:
        questions.append("Should this request wait for PI approval of pending governed engineering knowledge?")
    if recommendation_state == RECOMMENDATION_NOT_A_MEASUREMENT_METHOD:
        questions.append("Do you want a predictive equation, or should we wait for a supported measurement method to be approved?")
    return questions


def _pending_information_note(request, retrieval_result: dict[str, Any], recommendation_state: str) -> str | None:
    if request.execution_mode != "REAL_GOVERNED":
        return None
    if recommendation_state != RECOMMENDATION_NO_APPROVED_MODEL:
        return None
    if request.allow_pending_information_display and retrieval_result.get("pending_matches"):
        return "Pending governed engineering knowledge exists, but it is not Controller-approved and cannot be recommended."
    return "Pending governed engineering knowledge may exist, but it is not Controller-approved and is not used here."


def build_implementation_proposal(request, retrieval_result: dict[str, Any], intent, selection: dict[str, Any]) -> EngineeringImplementationProposal:
    selected_bundle = selection.get("selected_bundle")
    recommendation_state = selection.get("recommendation_state", "")
    bundle_lookup = _bundle_lookup(retrieval_result)
    if selected_bundle is None:
        model_ids: list[str] = []
        return EngineeringImplementationProposal(
            proposal_id=generate_proposal_id(request.request_id, recommendation_state, model_ids),
            request_id=request.request_id,
            original_query=request.original_query,
            interpreted_intent=model_to_dict(intent),
            requested_quantity_or_objective=request.engineering_query.get("requested_output") or ", ".join(request.engineering_query.get("requested_target_quantities", [])) or None,
            selected_model_ids=[],
            alternative_model_ids=[],
            recommendation_state=recommendation_state,
            recommendation_reasoning=list(selection.get("selection_reasoning", [])),
            confidence_or_support_summary="No approved applicable engineering model is available in the current governed result set.",
            pending_information_note=_pending_information_note(request, retrieval_result, recommendation_state),
            questions_for_user=_questions_for_user(model_to_dict(intent), [], recommendation_state),
            unresolved_gaps=list(retrieval_result.get("unresolved_query_requirements", [])),
            executable=False,
            authoritative=False,
            synthetic_evaluation=request.execution_mode != "REAL_GOVERNED",
            deterministic_signature=_signature(
                {
                    "request_id": request.request_id,
                    "recommendation_state": recommendation_state,
                    "selected_model_ids": model_ids,
                }
            ),
        )

    missing_required_inputs = identify_missing_required_inputs(request.engineering_query, selected_bundle)
    alt_models = alternative_models(selection, bundle_lookup)
    model_ids = [selected_bundle.get("candidate_record_id")] if selected_bundle.get("candidate_record_id") else []
    operating_condition_applicability = _operating_condition_applicability(request.engineering_query, selected_bundle)
    proposal = EngineeringImplementationProposal(
        proposal_id=generate_proposal_id(
            request.request_id,
            recommendation_state,
            model_ids + [item.get("candidate_record_id", "") for item in alt_models],
        ),
        request_id=request.request_id,
        original_query=request.original_query,
        interpreted_intent=model_to_dict(intent),
        requested_quantity_or_objective=request.engineering_query.get("requested_output") or ", ".join(request.engineering_query.get("requested_target_quantities", [])) or None,
        selected_model_ids=model_ids,
        alternative_model_ids=[item.get("candidate_record_id") for item in alt_models if item.get("candidate_record_id")],
        recommendation_state=recommendation_state,
        recommendation_reasoning=list(selection.get("selection_reasoning", [])),
        selected_model={
            "bundle_id": selected_bundle.get("bundle_id"),
            "candidate_name": selected_bundle.get("candidate_name"),
            "candidate_record_id": selected_bundle.get("candidate_record_id"),
            "candidate_node_id": selected_bundle.get("candidate_node_id"),
            "model_family": selected_bundle.get("model_family"),
        },
        alternative_models=alt_models,
        equation=selected_bundle.get("equation"),
        equation_purpose=selected_bundle.get("purpose"),
        predicted_output=", ".join(selected_bundle.get("target_quantities", [])) or None,
        required_inputs=list(selected_bundle.get("required_inputs", [])),
        known_inputs_supplied=known_input_records(request.engineering_query),
        missing_required_inputs=missing_required_inputs,
        variable_definitions=list(selected_bundle.get("variables", [])),
        parameter_definitions=list(selected_bundle.get("parameters", [])),
        supported_units=list(selected_bundle.get("units", [])),
        assumptions=list(selected_bundle.get("assumptions", [])),
        initial_conditions=list(selected_bundle.get("initial_conditions", [])),
        boundary_conditions=list(selected_bundle.get("boundary_conditions", [])),
        material_applicability=list(selected_bundle.get("applicable_materials", [])),
        process_or_regime_applicability=list(selected_bundle.get("applicable_regimes", [])),
        operating_condition_applicability=operating_condition_applicability,
        validity_conditions=list(selected_bundle.get("validity_conditions", [])),
        invalidity_conditions=list(selected_bundle.get("invalidity_conditions", [])),
        ordered_implementation_steps=ordered_implementation_steps(selected_bundle, missing_required_inputs),
        numerical_considerations=list(selected_bundle.get("numerical_considerations", [])),
        calibration_requirements=list(selected_bundle.get("calibration_requirements", [])),
        validation_checks=validation_checks(selected_bundle),
        expected_outputs=list(selected_bundle.get("outputs", [])),
        evidence_references=list(selected_bundle.get("evidence", [])),
        provenance=dict(selected_bundle.get("provenance", {})),
        verification_summary=dict(selected_bundle.get("verification_summary", {})),
        governance_summary=dict(selected_bundle.get("governance_summary", {})),
        approved_limitations=list(selected_bundle.get("approved_limitations", [])),
        required_warnings=list(dict.fromkeys(list(selected_bundle.get("required_warnings", [])) + list(selected_bundle.get("warnings", [])) + list(retrieval_result.get("global_warnings", [])))),
        confidence_or_support_summary=selected_bundle.get("verification_summary", {}).get("overall_summary", "") or selected_bundle.get("applicability_judgment", {}).get("classification", ""),
        pending_information_note=_pending_information_note(request, retrieval_result, recommendation_state),
        questions_for_user=_questions_for_user(model_to_dict(intent), missing_required_inputs, recommendation_state),
        unresolved_gaps=list(dict.fromkeys(list(selected_bundle.get("missing_information", [])) + list(retrieval_result.get("unresolved_query_requirements", [])))),
        implementation_statements=implementation_statements(selected_bundle, model_to_dict(intent), missing_required_inputs),
        executable=False,
        authoritative=False,
        synthetic_evaluation=request.execution_mode != "REAL_GOVERNED",
        deterministic_signature=_signature(
            {
                "request_id": request.request_id,
                "recommendation_state": recommendation_state,
                "selected_model_ids": model_ids,
                "alternative_model_ids": [item.get("candidate_record_id") for item in alt_models if item.get("candidate_record_id")],
                "missing_required_inputs": [item.get("label") for item in missing_required_inputs],
            }
        ),
    )
    return proposal
