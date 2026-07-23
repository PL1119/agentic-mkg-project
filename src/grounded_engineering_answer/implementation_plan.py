"""Non-executable implementation-plan generation."""

from __future__ import annotations

from src.engineering_knowledge import model_to_dict

from .answer_models import EngineeringImplementationPlan, generate_plan_id


def build_engineering_implementation_plan(request, bundle: dict, missing_information: list[dict]) -> EngineeringImplementationPlan | None:
    if not request.implementation_requested and request.requested_answer_type != "implementation_guidance":
        return None
    steps = []
    for step in bundle.get("implementation_procedure", []):
        steps.append(
            {
                "order": step.get("order"),
                "instruction": step.get("instruction"),
                "required_inputs": list(step.get("required_inputs", [])),
                "produced_outputs": list(step.get("produced_outputs", [])),
                "warnings": list(step.get("warnings", [])),
                "supporting_evidence": list(step.get("supporting_evidence", [])),
            }
        )
    validation_checks = []
    if bundle.get("validity_conditions"):
        validation_checks.append("Confirm that documented validity conditions are satisfied before use.")
    if bundle.get("invalidity_conditions"):
        validation_checks.append("Check documented invalidity conditions before applying the model.")
    failure_checks = [item.get("label") for item in bundle.get("invalidity_conditions", []) if item.get("label")]
    return EngineeringImplementationPlan(
        plan_id=generate_plan_id(bundle.get("candidate_node_id", ""), request.request_id),
        selected_model_id=bundle.get("candidate_node_id", ""),
        selected_model_name=bundle.get("candidate_name", ""),
        objective=f"Use {bundle.get('candidate_name')} only as a grounded, non-executable engineering procedure.",
        required_inputs=list(bundle.get("required_inputs", [])),
        input_units=list(bundle.get("units", [])),
        parameters=list(bundle.get("parameters", [])),
        assumptions=list(bundle.get("assumptions", [])),
        initial_conditions=list(bundle.get("initial_conditions", [])),
        boundary_conditions=list(bundle.get("boundary_conditions", [])),
        ordered_steps=steps,
        intermediate_quantities=[item.get("label") or item.get("name") for item in bundle.get("variables", []) if item.get("label") or item.get("name")],
        expected_outputs=list(bundle.get("outputs", [])),
        calibration_steps=list(bundle.get("calibration_requirements", [])),
        numerical_considerations=list(bundle.get("numerical_considerations", [])),
        validation_checks=validation_checks,
        stopping_conditions=["Stop if any required input, unit, or applicability condition remains unresolved."],
        failure_or_invalidity_checks=failure_checks,
        missing_prerequisites=missing_information,
        warnings=["Non-executable plan. No numerical prediction has been computed."] + list(bundle.get("warnings", [])),
        evidence=list(bundle.get("evidence", [])),
        provenance=dict(bundle.get("provenance", {})),
        verification_summary=dict(bundle.get("verification_summary", {})),
        governance_summary=dict(bundle.get("governance_summary", {})),
        executable=False,
    )
