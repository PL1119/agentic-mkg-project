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
  "packet_id": "engr_impl_request_e6b8307f8393_packet",
  "actor": "phase3c1_engineering_implementer",
  "request": {
    "request_id": "engr_impl_request_e6b8307f8393",
    "original_query": "Find a corrosion fatigue crack propagation model for titanium.",
    "engineering_query": {
      "evidence_requirement": "preferred",
      "implementation_requested": false,
      "known_inputs": [],
      "known_materials": [],
      "known_operating_conditions": [],
      "known_regimes": [],
      "maximum_candidates": 5,
      "maximum_support_nodes": 18,
      "natural_language_query": "Find a corrosion fatigue crack propagation model for titanium.",
      "parsed_constraints": [],
      "query_id": "engr_query_73cce28a2c22",
      "requested_output": null,
      "requested_target_quantities": [],
      "requested_task_type": "find_equation",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.engineering_query.v1",
      "unresolved_query_requirements": [
        "No explicit target quantity was recognized from the query."
      ]
    },
    "retrieval_result_id": "engr_result_8da121d6fb71",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\real_mode_out_of_domain.json",
    "retrieval_result": {
      "candidates": [],
      "deterministic_run_signature": "0953c89ac77b6e4e0583df2a3b13620cbb6bb7478064c0e6c1d20d478abb636f",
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
        "natural_language_query": "Find a corrosion fatigue crack propagation model for titanium.",
        "parsed_constraints": [],
        "query_id": "engr_query_73cce28a2c22",
        "requested_output": null,
        "requested_target_quantities": [],
        "requested_task_type": "find_equation",
        "retrieval_mode": "ENGINEERING_HYBRID_RULED",
        "schema_version": "phase3b1.engineering_query.v1",
        "unresolved_query_requirements": [
          "No explicit target quantity was recognized from the query."
        ]
      },
      "result_id": "engr_result_8da121d6fb71",
      "retrieval_explanation": "No eligible governed engineering candidates were available for the query under current governance constraints.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [],
      "timing": {
        "elapsed_seconds": 0.001938
      },
      "unresolved_query_requirements": [
        "No explicit target quantity was recognized from the query."
      ]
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
