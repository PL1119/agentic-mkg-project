# Engineering Implementation Verifier Task Prompt

Return only valid JSON matching the verification-result schema.

Rules:

- Review the supplied proposal independently.
- Use only packet evidence and provenance.
- Preserve exact identifiers and traceability.
- Report blocking issues, warnings, missing information, and requested revisions explicitly.

Packet:

```json
{
  "packet_id": "engr_impl_verify_packet_9744031325f9",
  "implementation_proposal": {
    "alternative_model_ids": [],
    "alternative_models": [],
    "approved_limitations": [],
    "assumptions": [],
    "authoritative": false,
    "boundary_conditions": [],
    "calibration_requirements": [],
    "confidence_or_support_summary": "No approved applicable engineering model is available in the current governed result set.",
    "deterministic_signature": "668a82b55524c1786a88cdfb61cca48cd9a37a3d24571e640397cbb4dd35253f",
    "equation": null,
    "equation_purpose": null,
    "evidence_references": [],
    "executable": false,
    "expected_outputs": [],
    "governance_summary": {},
    "implementation_statements": [],
    "initial_conditions": [],
    "interpreted_intent": {
      "comparison_requested": false,
      "implementation_requested": false,
      "measurement_requested": false,
      "prediction_requested": false,
      "primary_intent": "required_input_identification",
      "rationale": "The request asks for required or missing inputs.",
      "secondary_intents": []
    },
    "invalidity_conditions": [],
    "known_inputs_supplied": [],
    "material_applicability": [],
    "missing_required_inputs": [],
    "numerical_considerations": [],
    "operating_condition_applicability": [],
    "ordered_implementation_steps": [],
    "original_query": "What inputs are required to evaluate the Gaussian laser heat source model?",
    "parameter_definitions": [],
    "pending_information_note": "Pending governed engineering knowledge may exist, but it is not Controller-approved and is not used here.",
    "predicted_output": null,
    "process_or_regime_applicability": [],
    "proposal_id": "engr_impl_bc9f04b767e8",
    "provenance": {},
    "questions_for_user": [
      "Should this request wait for PI approval of pending governed engineering knowledge?"
    ],
    "recommendation_reasoning": [
      "No Controller-approved active engineering model is available in the current governed result set."
    ],
    "recommendation_state": "NO_APPROVED_MODEL",
    "request_id": "engr_impl_request_e302450322e4",
    "requested_quantity_or_objective": "heat source",
    "required_inputs": [],
    "required_warnings": [],
    "schema_version": "phase3c1.implementation_proposal.v1",
    "selected_model": null,
    "selected_model_ids": [],
    "supported_units": [],
    "synthetic_evaluation": false,
    "unresolved_gaps": [],
    "validation_checks": [],
    "validity_conditions": [],
    "variable_definitions": [],
    "verification_summary": {}
  },
  "engineering_request": {
    "allow_pending_information_display": false,
    "engineering_query": {
      "evidence_requirement": "preferred",
      "implementation_requested": false,
      "known_inputs": [
        "what"
      ],
      "known_materials": [],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "What inputs are required to evaluate the Gaussian laser heat source model?",
      "parsed_constraints": [
        {
          "confidence": 1.0,
          "constraint_type": "target_quantity",
          "method": "keyword_match",
          "normalized_value": "heat source",
          "source_phrase": "heat source",
          "user_supplied": true
        },
        {
          "confidence": 0.75,
          "constraint_type": "input_quantity",
          "method": "input_phrase",
          "normalized_value": "what",
          "source_phrase": "What inputs",
          "user_supplied": true
        }
      ],
      "query_id": "engr_query_63c5b1c3bbff",
      "requested_output": "heat source",
      "requested_target_quantities": [
        "heat source"
      ],
      "requested_task_type": "identify_missing_inputs",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": []
    },
    "execution_mode": "REAL_GOVERNED",
    "maximum_models_to_discuss": 2,
    "original_query": "What inputs are required to evaluate the Gaussian laser heat source model?",
    "request_id": "engr_impl_request_e302450322e4",
    "requested_detail_level": "standard",
    "retrieval_result": {
      "candidates": [],
      "deterministic_run_signature": "ebe6da05e8105f57ca892d35207c046aaa3cfb9bc21bf289c67fdd5ed06db1e2",
      "eligible_candidate_count": 0,
      "global_warnings": [
        "No Controller-accepted engineering knowledge is currently materialized in the real graph."
      ],
      "graph_version": null,
      "pending_matches": [],
      "query": {
        "evidence_requirement": "preferred",
        "implementation_requested": false,
        "known_inputs": [
          "what"
        ],
        "known_materials": [],
        "known_operating_conditions": [],
        "known_regimes": [],
        "maximum_candidates": 5,
        "maximum_support_nodes": 18,
        "natural_language_query": "What inputs are required to evaluate the Gaussian laser heat source model?",
        "parsed_constraints": [
          {
            "confidence": 1.0,
            "constraint_type": "target_quantity",
            "method": "keyword_match",
            "normalized_value": "heat source",
            "source_phrase": "heat source",
            "user_supplied": true
          },
          {
            "confidence": 0.75,
            "constraint_type": "input_quantity",
            "method": "input_phrase",
            "normalized_value": "what",
            "source_phrase": "What inputs",
            "user_supplied": true
          }
        ],
        "query_id": "engr_query_63c5b1c3bbff",
        "requested_output": "heat source",
        "requested_target_quantities": [
          "heat source"
        ],
        "requested_task_type": "identify_missing_inputs",
        "retrieval_mode": "ENGINEERING_HYBRID_RULED",
        "schema_version": "phase3b1.engineering_query.v1",
        "unresolved_query_requirements": []
      },
      "result_id": "engr_result_d1bfa3bb4311",
      "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [],
      "timing": {
        "elapsed_seconds": 0.002487
      },
      "unresolved_query_requirements": []
    },
    "retrieval_result_id": "engr_result_d1bfa3bb4311",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_required_inputs.json",
    "schema_version": "phase3c1.implementer_request.v1"
  },
  "retrieval_result": {
    "candidates": [],
    "deterministic_run_signature": "ebe6da05e8105f57ca892d35207c046aaa3cfb9bc21bf289c67fdd5ed06db1e2",
    "eligible_candidate_count": 0,
    "global_warnings": [
      "No Controller-accepted engineering knowledge is currently materialized in the real graph."
    ],
    "graph_version": null,
    "pending_matches": [],
    "query": {
      "evidence_requirement": "preferred",
      "implementation_requested": false,
      "known_inputs": [
        "what"
      ],
      "known_materials": [],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "What inputs are required to evaluate the Gaussian laser heat source model?",
      "parsed_constraints": [
        {
          "confidence": 1.0,
          "constraint_type": "target_quantity",
          "method": "keyword_match",
          "normalized_value": "heat source",
          "source_phrase": "heat source",
          "user_supplied": true
        },
        {
          "confidence": 0.75,
          "constraint_type": "input_quantity",
          "method": "input_phrase",
          "normalized_value": "what",
          "source_phrase": "What inputs",
          "user_supplied": true
        }
      ],
      "query_id": "engr_query_63c5b1c3bbff",
      "requested_output": "heat source",
      "requested_target_quantities": [
        "heat source"
      ],
      "requested_task_type": "identify_missing_inputs",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": []
    },
    "result_id": "engr_result_d1bfa3bb4311",
    "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
    "retrieval_mode": "ENGINEERING_HYBRID_RULED",
    "schema_version": "phase3b1.retrieval_result.v1",
    "support_bundles": [],
    "timing": {
      "elapsed_seconds": 0.002487
    },
    "unresolved_query_requirements": []
  },
  "support_bundles": [],
  "selected_support_bundle": null,
  "grounded_answer": {
    "alternative_models": [],
    "answer_id": "engr_answer_b8377b91abca",
    "answer_summary": "No Controller-approved engineering knowledge is currently available for this question.",
    "applicability_summary": {
      "disqualifying_conditions": [],
      "missing_information": [],
      "overall_applicability": "insufficient_information",
      "warnings": []
    },
    "assumptions": [],
    "boundary_conditions": [],
    "created_at": "2026-07-23T05:25:45Z",
    "deterministic_run_signature": "3782b966ee5278ecc53e35224455fd8b2979453c23f512e4b6a6d70420f5f8a1",
    "equation": null,
    "evidence": [],
    "governance_summary": {},
    "graph_version": null,
    "grounded_claims": [],
    "implementation_plan": null,
    "initial_conditions": [],
    "invalidity_conditions": [],
    "known_inputs": [
      "what"
    ],
    "limitations": [
      "This answer uses only retrieved governed engineering support bundles.",
      "No numerical prediction has been executed."
    ],
    "missing_information": [],
    "numerical_considerations": [],
    "original_user_query": "What inputs are required to evaluate the Gaussian laser heat source model?",
    "outcome": "NO_APPROVED_KNOWLEDGE",
    "parameters": [],
    "physical_meaning": null,
    "provenance": {},
    "request_id": "engr_answer_request_5e31785cdbb9",
    "required_inputs": [],
    "retrieval_result_id": "engr_result_d1bfa3bb4311",
    "schema_version": "phase3b2.grounded_engineering_answer.v1",
    "selected_model": null,
    "source_bundles": [],
    "support_bundle_ids": [],
    "synthetic_evaluation": false,
    "traceability": {},
    "units": [],
    "validity_conditions": [],
    "variables": [],
    "verification_summary": {},
    "warnings": [
      "No Controller-accepted engineering knowledge is currently materialized in the real graph."
    ],
    "what_it_predicts": null,
    "why_it_is_relevant": null
  },
  "governed_equation_record": null,
  "related_graph_nodes": [],
  "related_graph_edges": [],
  "verification_metadata": {},
  "governance_metadata": {},
  "provenance_metadata": {},
  "traceability": {},
  "known_inputs_supplied": [],
  "missing_required_inputs": [],
  "approved_limitations": [],
  "required_warnings": [],
  "evidence_references": [],
  "graph_references": [],
  "synthetic_evaluation": false,
  "execution_mode": "REAL_GOVERNED",
  "source_artifacts": {
    "implementation_proposal_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_implementer\\real_evaluation\\proposals\\real_mode_required_inputs_proposal.json",
    "engineering_request_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_implementer\\real_evaluation\\requests\\real_mode_required_inputs_request.json",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_required_inputs.json",
    "grounded_answer_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\grounded_engineering_answer\\answers\\real_mode_required_inputs_answer.json"
  },
  "schema_version": "phase3c2.implementation_verification_packet.v1"
}
```
