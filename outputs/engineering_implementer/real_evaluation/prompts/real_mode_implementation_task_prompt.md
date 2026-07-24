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
  "packet_id": "engr_impl_request_7ce996ea673e_packet",
  "actor": "phase3c1_engineering_implementer",
  "request": {
    "request_id": "engr_impl_request_7ce996ea673e",
    "original_query": "Retrieve the implementation procedure for the recoil pressure model.",
    "engineering_query": {
      "evidence_requirement": "preferred",
      "implementation_requested": true,
      "known_inputs": [],
      "known_materials": [],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "Retrieve the implementation procedure for the recoil pressure model.",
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
        }
      ],
      "query_id": "engr_query_09497dd27667",
      "requested_output": "recoil pressure",
      "requested_target_quantities": [
        "recoil pressure",
        "pressure"
      ],
      "requested_task_type": "retrieve_implementation",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": []
    },
    "retrieval_result_id": "engr_result_2e1aaf41ac41",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_implementation.json",
    "retrieval_result": {
      "candidates": [],
      "deterministic_run_signature": "c04b26f6b04f8b0d12685037bc59c0d083874b75aa613e848d540d64d6d1eeb4",
      "eligible_candidate_count": 0,
      "global_warnings": [
        "No Controller-accepted engineering knowledge is currently materialized in the real graph."
      ],
      "graph_version": null,
      "pending_matches": [],
      "query": {
        "evidence_requirement": "preferred",
        "implementation_requested": true,
        "known_inputs": [],
        "known_materials": [],
        "known_operating_conditions": [],
        "known_regimes": [],
        "maximum_candidates": 5,
        "maximum_support_nodes": 18,
        "natural_language_query": "Retrieve the implementation procedure for the recoil pressure model.",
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
          }
        ],
        "query_id": "engr_query_09497dd27667",
        "requested_output": "recoil pressure",
        "requested_target_quantities": [
          "recoil pressure",
          "pressure"
        ],
        "requested_task_type": "retrieve_implementation",
        "retrieval_mode": "ENGINEERING_HYBRID_RULED",
        "schema_version": "phase3b1.engineering_query.v1",
        "unresolved_query_requirements": []
      },
      "result_id": "engr_result_2e1aaf41ac41",
      "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [],
      "timing": {
        "elapsed_seconds": 0.001803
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
    "primary_intent": "implementation",
    "secondary_intents": [],
    "rationale": "The request asks how to implement or apply a model.",
    "prediction_requested": false,
    "measurement_requested": false,
    "implementation_requested": true,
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
