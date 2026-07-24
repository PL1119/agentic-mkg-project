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
  "packet_id": "engr_impl_verify_packet_bb55c67f9ae4",
  "implementation_proposal": {
    "alternative_model_ids": [],
    "alternative_models": [],
    "approved_limitations": [],
    "assumptions": [],
    "authoritative": false,
    "boundary_conditions": [],
    "calibration_requirements": [],
    "confidence_or_support_summary": "No approved applicable engineering model is available in the current governed result set.",
    "deterministic_signature": "f2de16cf2b79ede44a8025ef6f272f78ebddbea77d37d29ebcdcbae5cb99f904",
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
      "primary_intent": "explanation",
      "rationale": "The request is treated as an explanatory engineering question.",
      "secondary_intents": []
    },
    "invalidity_conditions": [],
    "known_inputs_supplied": [],
    "material_applicability": [],
    "missing_required_inputs": [],
    "numerical_considerations": [],
    "operating_condition_applicability": [],
    "ordered_implementation_steps": [],
    "original_query": "Find a heat source model for SYNTHETIC_ALLOY_Z.",
    "parameter_definitions": [],
    "pending_information_note": "Pending governed engineering knowledge may exist, but it is not Controller-approved and is not used here.",
    "predicted_output": null,
    "process_or_regime_applicability": [],
    "proposal_id": "engr_impl_63f2e65021a2",
    "provenance": {},
    "questions_for_user": [
      "Should this request wait for PI approval of pending governed engineering knowledge?"
    ],
    "recommendation_reasoning": [
      "No Controller-approved active engineering model is available in the current governed result set."
    ],
    "recommendation_state": "NO_APPROVED_MODEL",
    "request_id": "engr_impl_request_bf7903811985",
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
      "known_materials": [
        "SYNTHETIC_ALLOY_Z"
      ],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "Find a heat source model for SYNTHETIC_ALLOY_Z.",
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
          "confidence": 0.9,
          "constraint_type": "material",
          "method": "material_pattern",
          "normalized_value": "SYNTHETIC_ALLOY_Z",
          "source_phrase": "SYNTHETIC_ALLOY_Z",
          "user_supplied": true
        }
      ],
      "query_id": "engr_query_e21f5562fb96",
      "requested_output": "heat source",
      "requested_target_quantities": [
        "heat source"
      ],
      "requested_task_type": "find_equation",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": []
    },
    "execution_mode": "REAL_GOVERNED",
    "maximum_models_to_discuss": 2,
    "original_query": "Find a heat source model for SYNTHETIC_ALLOY_Z.",
    "request_id": "engr_impl_request_bf7903811985",
    "requested_detail_level": "standard",
    "retrieval_result": {
      "candidates": [],
      "deterministic_run_signature": "98cc3144201782f993f4a671fd1bdd429c4817405e5111efe6491b30e1040024",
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
        "known_materials": [
          "SYNTHETIC_ALLOY_Z"
        ],
        "known_operating_conditions": [],
        "known_regimes": [],
        "maximum_candidates": 5,
        "maximum_support_nodes": 18,
        "natural_language_query": "Find a heat source model for SYNTHETIC_ALLOY_Z.",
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
            "confidence": 0.9,
            "constraint_type": "material",
            "method": "material_pattern",
            "normalized_value": "SYNTHETIC_ALLOY_Z",
            "source_phrase": "SYNTHETIC_ALLOY_Z",
            "user_supplied": true
          }
        ],
        "query_id": "engr_query_e21f5562fb96",
        "requested_output": "heat source",
        "requested_target_quantities": [
          "heat source"
        ],
        "requested_task_type": "find_equation",
        "retrieval_mode": "ENGINEERING_HYBRID_RULED",
        "schema_version": "phase3b1.engineering_query.v1",
        "unresolved_query_requirements": []
      },
      "result_id": "engr_result_475495ad506a",
      "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [],
      "timing": {
        "elapsed_seconds": 0.002943
      },
      "unresolved_query_requirements": []
    },
    "retrieval_result_id": "engr_result_475495ad506a",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_incompatible_material.json",
    "schema_version": "phase3c1.implementer_request.v1"
  },
  "retrieval_result": {
    "candidates": [],
    "deterministic_run_signature": "98cc3144201782f993f4a671fd1bdd429c4817405e5111efe6491b30e1040024",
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
      "known_materials": [
        "SYNTHETIC_ALLOY_Z"
      ],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "Find a heat source model for SYNTHETIC_ALLOY_Z.",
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
          "confidence": 0.9,
          "constraint_type": "material",
          "method": "material_pattern",
          "normalized_value": "SYNTHETIC_ALLOY_Z",
          "source_phrase": "SYNTHETIC_ALLOY_Z",
          "user_supplied": true
        }
      ],
      "query_id": "engr_query_e21f5562fb96",
      "requested_output": "heat source",
      "requested_target_quantities": [
        "heat source"
      ],
      "requested_task_type": "find_equation",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": []
    },
    "result_id": "engr_result_475495ad506a",
    "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
    "retrieval_mode": "ENGINEERING_HYBRID_RULED",
    "schema_version": "phase3b1.retrieval_result.v1",
    "support_bundles": [],
    "timing": {
      "elapsed_seconds": 0.002943
    },
    "unresolved_query_requirements": []
  },
  "support_bundles": [],
  "selected_support_bundle": null,
  "grounded_answer": {
    "alternative_models": [],
    "answer_id": "engr_answer_f5058b4e4a11",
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
    "deterministic_run_signature": "590a6632671b1c8bf2081a0959ca41ed36b18509fb13c3be79c1d097c833404f",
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
    "original_user_query": "Find a heat source model for SYNTHETIC_ALLOY_Z.",
    "outcome": "NO_APPROVED_KNOWLEDGE",
    "parameters": [],
    "physical_meaning": null,
    "provenance": {},
    "request_id": "engr_answer_request_46465f4259be",
    "required_inputs": [],
    "retrieval_result_id": "engr_result_475495ad506a",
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
    "implementation_proposal_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_implementer\\real_evaluation\\proposals\\real_mode_incompatible_material_proposal.json",
    "engineering_request_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_implementer\\real_evaluation\\requests\\real_mode_incompatible_material_request.json",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_incompatible_material.json",
    "grounded_answer_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\grounded_engineering_answer\\answers\\real_mode_incompatible_material_answer.json"
  },
  "schema_version": "phase3c2.implementation_verification_packet.v1"
}
```
