# Engineering Implementer Task Prompt

Read the packet below and return only valid JSON matching the `implementation_proposal` schema.

Grounding rules:

- Use only supplied support bundles.
- Preserve exact equations and provenance.
- Keep unsupported fields empty or mark them as missing.
- Do not invent measurement procedures.
- Do not claim the plan is executable or authoritative.

Packet:

```json
{
  "packet_id": "engr_impl_request_dc62921983a4_packet",
  "actor": "phase3c1_engineering_implementer",
  "request": {
    "request_id": "engr_impl_request_dc62921983a4",
    "original_query": "Find a heat source model for SYNTHETIC_ALLOY_Z.",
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
    "retrieval_result_id": "engr_result_2d8d7ed6c32a",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\synthetic_mode_incompatible_material.json",
    "retrieval_result": {
      "candidates": [],
      "deterministic_run_signature": "500fc6bc8663867a3d175df2dc75933ee7ccc5b779faf66a1688805a770db6d6",
      "eligible_candidate_count": 0,
      "global_warnings": [
        "Synthetic evaluation mode is active. Results are not production knowledge."
      ],
      "graph_version": "engineering_graph_v0001",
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
      "result_id": "engr_result_2d8d7ed6c32a",
      "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [],
      "timing": {
        "elapsed_seconds": 0.07093
      },
      "unresolved_query_requirements": []
    },
    "requested_detail_level": "standard",
    "allow_pending_information_display": false,
    "maximum_models_to_discuss": 2,
    "execution_mode": "SYNTHETIC_EVALUATION",
    "schema_version": "phase3c1.implementer_request.v1"
  },
  "interpreted_intent": {
    "primary_intent": "explanation",
    "secondary_intents": [],
    "rationale": "The request is treated as an explanatory engineering question.",
    "prediction_requested": false,
    "measurement_requested": false,
    "implementation_requested": false,
    "comparison_requested": false
  },
  "approved_support_bundles": [],
  "global_warnings": [
    "Synthetic evaluation mode is active. Results are not production knowledge."
  ],
  "pending_matches": [],
  "governed_graph_version": "engineering_graph_v0001",
  "instructions": [
    "Use only the supplied governed support bundles.",
    "Do not use outside knowledge or browse for missing facts.",
    "Do not invent variables, units, ranges, or measurement procedures.",
    "Remain non-authoritative and non-executable."
  ],
  "schema_version": "phase3c1.implementer_input_packet.v1"
}
```
