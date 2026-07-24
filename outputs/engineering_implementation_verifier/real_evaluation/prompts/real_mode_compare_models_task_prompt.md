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
  "packet_id": "engr_impl_verify_packet_bc965e707e4f",
  "implementation_proposal": {
    "alternative_model_ids": [],
    "alternative_models": [],
    "approved_limitations": [],
    "assumptions": [],
    "authoritative": false,
    "boundary_conditions": [],
    "calibration_requirements": [],
    "confidence_or_support_summary": "No approved applicable engineering model is available in the current governed result set.",
    "deterministic_signature": "aea23b1fe55922b28a3510c58d8347c92a1d43653972767124ec1f5a8add7d13",
    "equation": null,
    "equation_purpose": null,
    "evidence_references": [],
    "executable": false,
    "expected_outputs": [],
    "governance_summary": {},
    "implementation_statements": [],
    "initial_conditions": [],
    "interpreted_intent": {
      "comparison_requested": true,
      "implementation_requested": false,
      "measurement_requested": false,
      "prediction_requested": false,
      "primary_intent": "model_comparison",
      "rationale": "The request explicitly compares candidate models.",
      "secondary_intents": []
    },
    "invalidity_conditions": [],
    "known_inputs_supplied": [],
    "material_applicability": [],
    "missing_required_inputs": [],
    "numerical_considerations": [],
    "operating_condition_applicability": [],
    "ordered_implementation_steps": [],
    "original_query": "Compare the available pressure and heat source models.",
    "parameter_definitions": [],
    "pending_information_note": "Pending governed engineering knowledge may exist, but it is not Controller-approved and is not used here.",
    "predicted_output": null,
    "process_or_regime_applicability": [],
    "proposal_id": "engr_impl_6e81dc30ad05",
    "provenance": {},
    "questions_for_user": [
      "Should this request wait for PI approval of pending governed engineering knowledge?"
    ],
    "recommendation_reasoning": [
      "No Controller-approved active engineering model is available in the current governed result set."
    ],
    "recommendation_state": "NO_APPROVED_MODEL",
    "request_id": "engr_impl_request_aba3c600eb1a",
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
      "known_inputs": [],
      "known_materials": [],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "Compare the available pressure and heat source models.",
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
          "confidence": 1.0,
          "constraint_type": "target_quantity",
          "method": "keyword_match",
          "normalized_value": "pressure",
          "source_phrase": "pressure",
          "user_supplied": true
        }
      ],
      "query_id": "engr_query_9796f43c476b",
      "requested_output": "heat source",
      "requested_target_quantities": [
        "heat source",
        "pressure"
      ],
      "requested_task_type": "compare_models",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": []
    },
    "execution_mode": "REAL_GOVERNED",
    "maximum_models_to_discuss": 2,
    "original_query": "Compare the available pressure and heat source models.",
    "request_id": "engr_impl_request_aba3c600eb1a",
    "requested_detail_level": "standard",
    "retrieval_result": {
      "candidates": [],
      "deterministic_run_signature": "69a18efce1bd394e2442adc76238d969534ea49ca93dabde1fe95008a40dfd4a",
      "eligible_candidate_count": 0,
      "global_warnings": [
        "No Controller-accepted engineering knowledge is currently materialized in the real graph."
      ],
      "graph_version": null,
      "pending_matches": [],
      "query": {
        "evidence_requirement": "preferred",
        "implementation_requested": false,
        "known_inputs": [],
        "known_materials": [],
        "known_operating_conditions": [],
        "known_regimes": [],
        "maximum_candidates": 5,
        "maximum_support_nodes": 18,
        "natural_language_query": "Compare the available pressure and heat source models.",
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
            "confidence": 1.0,
            "constraint_type": "target_quantity",
            "method": "keyword_match",
            "normalized_value": "pressure",
            "source_phrase": "pressure",
            "user_supplied": true
          }
        ],
        "query_id": "engr_query_9796f43c476b",
        "requested_output": "heat source",
        "requested_target_quantities": [
          "heat source",
          "pressure"
        ],
        "requested_task_type": "compare_models",
        "retrieval_mode": "ENGINEERING_HYBRID_RULED",
        "schema_version": "phase3b1.engineering_query.v1",
        "unresolved_query_requirements": []
      },
      "result_id": "engr_result_7ae142e3a222",
      "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [],
      "timing": {
        "elapsed_seconds": 0.001894
      },
      "unresolved_query_requirements": []
    },
    "retrieval_result_id": "engr_result_7ae142e3a222",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_compare_models.json",
    "schema_version": "phase3c1.implementer_request.v1"
  },
  "retrieval_result": {
    "candidates": [],
    "deterministic_run_signature": "69a18efce1bd394e2442adc76238d969534ea49ca93dabde1fe95008a40dfd4a",
    "eligible_candidate_count": 0,
    "global_warnings": [
      "No Controller-accepted engineering knowledge is currently materialized in the real graph."
    ],
    "graph_version": null,
    "pending_matches": [],
    "query": {
      "evidence_requirement": "preferred",
      "implementation_requested": false,
      "known_inputs": [],
      "known_materials": [],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "Compare the available pressure and heat source models.",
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
          "confidence": 1.0,
          "constraint_type": "target_quantity",
          "method": "keyword_match",
          "normalized_value": "pressure",
          "source_phrase": "pressure",
          "user_supplied": true
        }
      ],
      "query_id": "engr_query_9796f43c476b",
      "requested_output": "heat source",
      "requested_target_quantities": [
        "heat source",
        "pressure"
      ],
      "requested_task_type": "compare_models",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": []
    },
    "result_id": "engr_result_7ae142e3a222",
    "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
    "retrieval_mode": "ENGINEERING_HYBRID_RULED",
    "schema_version": "phase3b1.retrieval_result.v1",
    "support_bundles": [],
    "timing": {
      "elapsed_seconds": 0.001894
    },
    "unresolved_query_requirements": []
  },
  "support_bundles": [],
  "selected_support_bundle": null,
  "grounded_answer": {
    "alternative_models": [],
    "answer_id": "engr_answer_1492508a5cbf",
    "answer_summary": "No Controller-approved engineering knowledge is currently available for this question.",
    "applicability_summary": {
      "disqualifying_conditions": [],
      "missing_information": [],
      "overall_applicability": "insufficient_information",
      "warnings": []
    },
    "assumptions": [],
    "boundary_conditions": [],
    "created_at": "2026-07-23T05:25:44Z",
    "deterministic_run_signature": "695346110f195d7a7cf7f2250ab935426d89d72ea94769273213dfaff0e3cd81",
    "equation": null,
    "evidence": [],
    "governance_summary": {},
    "graph_version": null,
    "grounded_claims": [],
    "implementation_plan": null,
    "initial_conditions": [],
    "invalidity_conditions": [],
    "known_inputs": [],
    "limitations": [
      "This answer uses only retrieved governed engineering support bundles.",
      "No numerical prediction has been executed."
    ],
    "missing_information": [],
    "numerical_considerations": [],
    "original_user_query": "Compare the available pressure and heat source models.",
    "outcome": "NO_APPROVED_KNOWLEDGE",
    "parameters": [],
    "physical_meaning": null,
    "provenance": {},
    "request_id": "engr_answer_request_aa2c1353b085",
    "required_inputs": [],
    "retrieval_result_id": "engr_result_7ae142e3a222",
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
    "implementation_proposal_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_implementer\\real_evaluation\\proposals\\real_mode_compare_models_proposal.json",
    "engineering_request_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_implementer\\real_evaluation\\requests\\real_mode_compare_models_request.json",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_compare_models.json",
    "grounded_answer_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\grounded_engineering_answer\\answers\\real_mode_compare_models_answer.json"
  },
  "schema_version": "phase3c2.implementation_verification_packet.v1"
}
```
