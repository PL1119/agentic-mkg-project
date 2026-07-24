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
  "packet_id": "engr_impl_request_53a8381b5b28_packet",
  "actor": "phase3c1_engineering_implementer",
  "request": {
    "request_id": "engr_impl_request_53a8381b5b28",
    "original_query": "Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius.",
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
    "retrieval_result_id": "engr_result_23d6abcfa73a",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_heat_source_model.json",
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
    "requested_detail_level": "standard",
    "allow_pending_information_display": false,
    "maximum_models_to_discuss": 2,
    "execution_mode": "REAL_GOVERNED",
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
    "No Controller-accepted engineering knowledge is currently materialized in the real graph."
  ],
  "pending_matches": [],
  "governed_graph_version": null,
  "instructions": [
    "Use only the supplied governed support bundles.",
    "Do not use outside knowledge or browse for missing facts.",
    "Do not invent variables, units, ranges, or measurement procedures.",
    "Remain non-authoritative and non-executable."
  ],
  "schema_version": "phase3c1.implementer_input_packet.v1"
}
```
