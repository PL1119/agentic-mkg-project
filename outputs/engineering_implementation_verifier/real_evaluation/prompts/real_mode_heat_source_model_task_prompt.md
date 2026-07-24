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
  "packet_id": "engr_impl_verify_packet_a6972f72edeb",
  "implementation_proposal": {
    "alternative_model_ids": [],
    "alternative_models": [],
    "approved_limitations": [],
    "assumptions": [],
    "authoritative": false,
    "boundary_conditions": [],
    "calibration_requirements": [],
    "confidence_or_support_summary": "No approved applicable engineering model is available in the current governed result set.",
    "deterministic_signature": "80908332dad881ed450af88b2d7fb450d1d291327c457270cbcfedea88cb8407",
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
    "original_query": "Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius.",
    "parameter_definitions": [],
    "pending_information_note": "Pending governed engineering knowledge may exist, but it is not Controller-approved and is not used here.",
    "predicted_output": null,
    "process_or_regime_applicability": [],
    "proposal_id": "engr_impl_93b544ad8c20",
    "provenance": {},
    "questions_for_user": [
      "Should this request wait for PI approval of pending governed engineering knowledge?"
    ],
    "recommendation_reasoning": [
      "No Controller-approved active engineering model is available in the current governed result set."
    ],
    "recommendation_state": "NO_APPROVED_MODEL",
    "request_id": "engr_impl_request_53a8381b5b28",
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
        "laser power",
        "effective beam radius"
      ],
      "known_materials": [
        "SYNTHETIC_ALLOY_B"
      ],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius.",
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
          "normalized_value": "SYNTHETIC_ALLOY_B",
          "source_phrase": "SYNTHETIC_ALLOY_B",
          "user_supplied": true
        },
        {
          "confidence": 0.55,
          "constraint_type": "input_quantity",
          "method": "with_clause",
          "normalized_value": "laser power",
          "source_phrase": "laser power",
          "user_supplied": false
        },
        {
          "confidence": 0.55,
          "constraint_type": "input_quantity",
          "method": "with_clause",
          "normalized_value": "effective beam radius",
          "source_phrase": "effective beam radius.",
          "user_supplied": false
        }
      ],
      "query_id": "engr_query_7ece3e5e3d19",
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
    "original_query": "Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius.",
    "request_id": "engr_impl_request_53a8381b5b28",
    "requested_detail_level": "standard",
    "retrieval_result": {
      "candidates": [],
      "deterministic_run_signature": "3b9a1a6a353b53e82b8fc2723c342da4b6c5ab5ae2ff275702365b70f3667253",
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
          "laser power",
          "effective beam radius"
        ],
        "known_materials": [
          "SYNTHETIC_ALLOY_B"
        ],
        "known_operating_conditions": [],
        "known_regimes": [],
        "maximum_candidates": 5,
        "maximum_support_nodes": 18,
        "natural_language_query": "Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius.",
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
            "normalized_value": "SYNTHETIC_ALLOY_B",
            "source_phrase": "SYNTHETIC_ALLOY_B",
            "user_supplied": true
          },
          {
            "confidence": 0.55,
            "constraint_type": "input_quantity",
            "method": "with_clause",
            "normalized_value": "laser power",
            "source_phrase": "laser power",
            "user_supplied": false
          },
          {
            "confidence": 0.55,
            "constraint_type": "input_quantity",
            "method": "with_clause",
            "normalized_value": "effective beam radius",
            "source_phrase": "effective beam radius.",
            "user_supplied": false
          }
        ],
        "query_id": "engr_query_7ece3e5e3d19",
        "requested_output": "heat source",
        "requested_target_quantities": [
          "heat source"
        ],
        "requested_task_type": "find_equation",
        "retrieval_mode": "ENGINEERING_HYBRID_RULED",
        "schema_version": "phase3b1.engineering_query.v1",
        "unresolved_query_requirements": []
      },
      "result_id": "engr_result_23d6abcfa73a",
      "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [],
      "timing": {
        "elapsed_seconds": 0.003435
      },
      "unresolved_query_requirements": []
    },
    "retrieval_result_id": "engr_result_23d6abcfa73a",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_heat_source_model.json",
    "schema_version": "phase3c1.implementer_request.v1"
  },
  "retrieval_result": {
    "candidates": [],
    "deterministic_run_signature": "3b9a1a6a353b53e82b8fc2723c342da4b6c5ab5ae2ff275702365b70f3667253",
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
        "laser power",
        "effective beam radius"
      ],
      "known_materials": [
        "SYNTHETIC_ALLOY_B"
      ],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius.",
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
          "normalized_value": "SYNTHETIC_ALLOY_B",
          "source_phrase": "SYNTHETIC_ALLOY_B",
          "user_supplied": true
        },
        {
          "confidence": 0.55,
          "constraint_type": "input_quantity",
          "method": "with_clause",
          "normalized_value": "laser power",
          "source_phrase": "laser power",
          "user_supplied": false
        },
        {
          "confidence": 0.55,
          "constraint_type": "input_quantity",
          "method": "with_clause",
          "normalized_value": "effective beam radius",
          "source_phrase": "effective beam radius.",
          "user_supplied": false
        }
      ],
      "query_id": "engr_query_7ece3e5e3d19",
      "requested_output": "heat source",
      "requested_target_quantities": [
        "heat source"
      ],
      "requested_task_type": "find_equation",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": []
    },
    "result_id": "engr_result_23d6abcfa73a",
    "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
    "retrieval_mode": "ENGINEERING_HYBRID_RULED",
    "schema_version": "phase3b1.retrieval_result.v1",
    "support_bundles": [],
    "timing": {
      "elapsed_seconds": 0.003435
    },
    "unresolved_query_requirements": []
  },
  "support_bundles": [],
  "selected_support_bundle": null,
  "grounded_answer": {
    "alternative_models": [],
    "answer_id": "engr_answer_159b58fa0e09",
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
    "deterministic_run_signature": "8d8bf64652e1b07b6722f82cc5d5c7163052fc66b9e58e829e90022599940f3e",
    "equation": null,
    "evidence": [],
    "governance_summary": {},
    "graph_version": null,
    "grounded_claims": [],
    "implementation_plan": null,
    "initial_conditions": [],
    "invalidity_conditions": [],
    "known_inputs": [
      "laser power",
      "effective beam radius"
    ],
    "limitations": [
      "This answer uses only retrieved governed engineering support bundles.",
      "No numerical prediction has been executed."
    ],
    "missing_information": [],
    "numerical_considerations": [],
    "original_user_query": "Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius.",
    "outcome": "NO_APPROVED_KNOWLEDGE",
    "parameters": [],
    "physical_meaning": null,
    "provenance": {},
    "request_id": "engr_answer_request_d3ea6c858871",
    "required_inputs": [],
    "retrieval_result_id": "engr_result_23d6abcfa73a",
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
    "implementation_proposal_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_implementer\\real_evaluation\\proposals\\real_mode_heat_source_model_proposal.json",
    "engineering_request_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_implementer\\real_evaluation\\requests\\real_mode_heat_source_model_request.json",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_heat_source_model.json",
    "grounded_answer_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\grounded_engineering_answer\\answers\\real_mode_heat_source_model_answer.json"
  },
  "schema_version": "phase3c2.implementation_verification_packet.v1"
}
```
