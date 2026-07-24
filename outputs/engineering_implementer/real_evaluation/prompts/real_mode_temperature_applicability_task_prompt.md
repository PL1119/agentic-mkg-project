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
  "packet_id": "engr_impl_request_e4b8380873f2_packet",
  "actor": "phase3c1_engineering_implementer",
  "request": {
    "request_id": "engr_impl_request_e4b8380873f2",
    "original_query": "Is the recoil pressure model valid at 1800 K for SYNTHETIC_ALLOY_A?",
    "engineering_query": {
      "evidence_requirement": "preferred",
      "implementation_requested": false,
      "known_inputs": [],
      "known_materials": [
        "SYNTHETIC_ALLOY_A"
      ],
      "known_operating_conditions": [
        {
          "kind": "numeric_condition",
          "quantity": "temperature",
          "raw_text": "1800 k",
          "unit": "K",
          "value": 1800.0
        }
      ],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "Is the recoil pressure model valid at 1800 K for SYNTHETIC_ALLOY_A?",
      "parsed_constraints": [
        {
          "confidence": 1.0,
          "constraint_type": "target_quantity",
          "method": "keyword_match",
          "normalized_value": "recoil pressure",
          "source_phrase": "recoil pressure",
          "user_supplied": true
        },
        {
          "confidence": 1.0,
          "constraint_type": "target_quantity",
          "method": "keyword_match",
          "normalized_value": "pressure",
          "source_phrase": "pressure",
          "user_supplied": true
        },
        {
          "confidence": 0.9,
          "constraint_type": "material",
          "method": "material_pattern",
          "normalized_value": "SYNTHETIC_ALLOY_A",
          "source_phrase": "SYNTHETIC_ALLOY_A",
          "user_supplied": true
        },
        {
          "confidence": 0.95,
          "constraint_type": "operating_condition",
          "method": "numeric_pattern",
          "normalized_value": {
            "kind": "numeric_condition",
            "quantity": "temperature",
            "raw_text": "1800 k",
            "unit": "K",
            "value": 1800.0
          },
          "source_phrase": "1800 k",
          "user_supplied": true
        }
      ],
      "query_id": "engr_query_d2ac052135cf",
      "requested_output": "recoil pressure",
      "requested_target_quantities": [
        "recoil pressure",
        "pressure"
      ],
      "requested_task_type": "find_equation",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": []
    },
    "retrieval_result_id": "engr_result_e34612c9f37c",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_temperature_applicability.json",
    "retrieval_result": {
      "candidates": [],
      "deterministic_run_signature": "0fe0d84eee4cb86c36f5bbcfeb3c2588f95426bccd8b37634877212e973da684",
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
          "SYNTHETIC_ALLOY_A"
        ],
        "known_operating_conditions": [
          {
            "kind": "numeric_condition",
            "quantity": "temperature",
            "raw_text": "1800 k",
            "unit": "K",
            "value": 1800.0
          }
        ],
        "known_regimes": [],
        "maximum_candidates": 5,
        "maximum_support_nodes": 18,
        "natural_language_query": "Is the recoil pressure model valid at 1800 K for SYNTHETIC_ALLOY_A?",
        "parsed_constraints": [
          {
            "confidence": 1.0,
            "constraint_type": "target_quantity",
            "method": "keyword_match",
            "normalized_value": "recoil pressure",
            "source_phrase": "recoil pressure",
            "user_supplied": true
          },
          {
            "confidence": 1.0,
            "constraint_type": "target_quantity",
            "method": "keyword_match",
            "normalized_value": "pressure",
            "source_phrase": "pressure",
            "user_supplied": true
          },
          {
            "confidence": 0.9,
            "constraint_type": "material",
            "method": "material_pattern",
            "normalized_value": "SYNTHETIC_ALLOY_A",
            "source_phrase": "SYNTHETIC_ALLOY_A",
            "user_supplied": true
          },
          {
            "confidence": 0.95,
            "constraint_type": "operating_condition",
            "method": "numeric_pattern",
            "normalized_value": {
              "kind": "numeric_condition",
              "quantity": "temperature",
              "raw_text": "1800 k",
              "unit": "K",
              "value": 1800.0
            },
            "source_phrase": "1800 k",
            "user_supplied": true
          }
        ],
        "query_id": "engr_query_d2ac052135cf",
        "requested_output": "recoil pressure",
        "requested_target_quantities": [
          "recoil pressure",
          "pressure"
        ],
        "requested_task_type": "find_equation",
        "retrieval_mode": "ENGINEERING_HYBRID_RULED",
        "schema_version": "phase3b1.engineering_query.v1",
        "unresolved_query_requirements": []
      },
      "result_id": "engr_result_e34612c9f37c",
      "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [],
      "timing": {
        "elapsed_seconds": 0.002288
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
