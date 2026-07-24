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
  "packet_id": "engr_impl_request_04968ad5f6a7_packet",
  "actor": "phase3c1_engineering_implementer",
  "request": {
    "request_id": "engr_impl_request_04968ad5f6a7",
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
    "retrieval_result_id": "engr_result_5fa56f22ad92",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\synthetic_mode_heat_source_model.json",
    "retrieval_result": {
      "candidates": [
        {
          "applicability_classification": "applicable",
          "candidate_id": "candidate_egn_eqmodel_7c978ebcd06c",
          "candidate_name": "Gaussian laser heat source",
          "candidate_node_id": "egn_eqmodel_7c978ebcd06c",
          "candidate_record_id": "ekr_model_d0658de95faa",
          "component_scores": {
            "evidence_completeness": 1.0,
            "governance_eligibility": 1.0,
            "implementation_availability": 0.5,
            "input_output_match": 1.0,
            "lexical_relevance": 0.53397,
            "material_applicability_match": 1.0,
            "operating_condition_match": 0.5,
            "provenance_completeness": 0.857143,
            "regime_match": 0.5,
            "target_quantity_match": 0.0,
            "verification_quality": 1.0
          },
          "disqualifying_conditions": [],
          "governance_summary": {
            "accepted_materialized": true,
            "active": true,
            "graph_version_introduced": "engineering_graph_v0001",
            "lifecycle_status": "verified",
            "verification_status": "verified"
          },
          "matched_fields": {
            "inputs": [
              "effective beam radius",
              "laser power"
            ],
            "materials": [
              "synthetic_alloy_b"
            ],
            "regimes": [],
            "target_quantities": []
          },
          "ranking_explanation": "Gaussian laser heat source ranked with lexical=0.534, target=0.000, applicability=applicable.",
          "schema_version": "phase3b1.retrieval_candidate.v1",
          "total_score": 0.611654,
          "unmatched_query_constraints": [
            "heat source"
          ],
          "verification_summary": {
            "label": "verified",
            "missing_information": [
              "BOUNDARY_CONDITION: No boundary conditions information is documented in the Builder record.",
              "INITIAL_CONDITION: No initial conditions information is documented in the Builder record.",
              "INVALIDITY: The Builder record does not identify unsupported regimes or invalidity conditions.",
              "MATERIAL_APPLICABILITY: No material applicability claim is documented by the Builder.",
              "NUMERICAL: The equation contains division-like structure, but no numerical caveats are documented.",
              "UNIT: No explicit unit text is available in the Builder record.",
              "VALIDITY_RANGE: No explicit validity range is documented by the Builder."
            ],
            "node_id": "egn_verification_70221b115658",
            "overall_status": "verified",
            "overall_summary": "Important scientific information remains incomplete; under_review is recommended.",
            "recommended_lifecycle_status": "verified",
            "requested_revisions": [
              "Add numerical stability or singularity notes if relevant.",
              "Document known unsupported regimes or state that they remain unknown."
            ],
            "verification_id": "ver_470a8383d82b"
          },
          "warnings": []
        }
      ],
      "deterministic_run_signature": "4f95f332d7c7681754ec4663ada0d4ff4e4ac4916dbb3ed3d55171cc8f024664",
      "eligible_candidate_count": 1,
      "global_warnings": [
        "Synthetic evaluation mode is active. Results are not production knowledge."
      ],
      "graph_version": "engineering_graph_v0001",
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
      "result_id": "engr_result_5fa56f22ad92",
      "retrieval_explanation": "Eligible governed engineering candidates were retrieved with ruled lexical ranking and bounded support-subgraph assembly.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [
        {
          "alternatives": [],
          "applicability_judgment": {
            "classification": "applicable",
            "disqualifying_conditions": [],
            "evidence_ids": [
              "egn_evidence_8ac4cfa64132",
              "egn_evidence_c26e3e27fff9",
              "egn_evidence_5ebb44e56f14"
            ],
            "reasons": [
              "Candidate explicitly applies to requested material SYNTHETIC_ALLOY_B."
            ],
            "warnings": []
          },
          "applicable_materials": [
            {
              "label": "SYNTHETIC_ALLOY_A",
              "node_id": "egn_material_2318a070805c",
              "normalized_identifier": "synthetic_alloy_a",
              "support_annotation": null
            },
            {
              "label": "SYNTHETIC_ALLOY_B",
              "node_id": "egn_material_796b6551c500",
              "normalized_identifier": "synthetic_alloy_b",
              "support_annotation": null
            }
          ],
          "applicable_regimes": [
            "Source-scoped context involving laser absorption"
          ],
          "assumptions": [
            {
              "condition_type": "assumption",
              "directly_extracted": true,
              "label": "Gaussian beam profile",
              "node_id": "egn_condition_732c5bd81281",
              "structured_range": null,
              "support_annotation": {
                "confidence": null,
                "field_path": "assumptions",
                "label": "direct",
                "rationale": null,
                "supporting_evidence_ids": [
                  "ev_ec181d3c5827"
                ],
                "warning": null
              }
            }
          ],
          "boundary_conditions": [],
          "bundle_id": "engr_bundle_1a1bdc617c19",
          "calibration_requirements": [],
          "candidate_name": "Gaussian laser heat source",
          "candidate_node_id": "egn_eqmodel_7c978ebcd06c",
          "candidate_record_id": "ekr_model_d0658de95faa",
          "equation": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
          "evidence": [
            {
              "chunk_id": null,
              "direct_quotation": false,
              "evidence_strength": "moderate",
              "evidence_text": "Laser intensity is maximum at the center and is generally modeled by a Gaussian distribution.",
              "evidence_type": "paraphrase",
              "label": "Laser intensity is maximum at the center and is generally modeled by a Gaussian ",
              "node_id": "egn_evidence_8ac4cfa64132",
              "page": 45,
              "paper_id": "paper_04",
              "section_id": "paper_04_section_laser"
            },
            {
              "chunk_id": null,
              "direct_quotation": true,
              "evidence_strength": "moderate",
              "evidence_text": "\u03b5x \u00bc vu\nvx; \u03b5y \u00bc vv\nvy; \u03b5z \u00bc vw\nvz\n(6)\ngxy \u00bc vu\nvy \u00fe vv\nvx; gyz \u00bc vv\nvz \u00fe vw\nvy; gzx \u00bc vw\nvx \u00fe vu\nvz\n(7)\nwhere u, v and w represent the displacements along the x, y\nand z direction. \u03b5x, \u03b5y and \u03b5z represents the normal strains in x,\ny and z directions respectively and gxy, gyz and gzx represents\nthe shear strain in xy, yz, and zx planes respectively. The\nthermal strains are considered to be equal in three directions\nconsidering isotropic material. The sum of the incremental\nplastic strain, incremental thermal strain and incremental\nelastic strain gives the increment of the total strain, which is\nrepresented as\nfd\u03b5g \u00bc\n&\nd\u03b5t'\n\u00fe fd\u03b5pg \u00fe fd\u03b5eg\n(8)\nThe incremental stress can be mathematically represented\naccording to the Prandtl-Reuss \ufb02ow rule and Von-Mises yield\ncriteria as,\nfdsg \u00bc\n(\nDep\n)\nfd\u03b5g % \u00bdDe*fag\u00f0DT\u00de\n(9)\nwhere\n(\nDep\n)\n\u00bc\n \n\u00bdDe* % \u00bdDe*\n#vf\nvs\n*#vf\nvs\n*T\n\u00bdD\u03b5*\n1\n3G \u00fe ET\n!\n(10)\nwhere \u00bdDe* is the elasticity matrix consisting of mechanical\nproperties like Poisson\u2019s ratio m and Young\u2019s Modulus E (GPa),\nET is the local slope between stress and plastic strain of the\nparticular material, G represents the shear modulus (GPa) and\na is the thermal expansion. The \ufb01rst part of the equation of\n\u00bdDep* is due to the elastic response of the material or recovery\nof elastic response when the materials in the plastic zone. The\nsecond term of the equation is due to the plastic \ufb02ow of ma-\nterial, which is zero when the material is elastic zone only.\nThe mechanical boundary conditions in modeling and real\npractical cases are very similar.\n7.3.\nGoverning equation for thermo \ufb02uid analysis\nAccording to Mishra and Kumar [411], The governing equation\nof the analysis take into account the mass, momentum and\nenergy transport in the powder and in the solid domain. The\nequation to represent the mass transport is\nVu \u00bc 0\n(11)\nwhere u represents the molten metal \ufb02ow velocity vector. All\nthe energy that is given in the form of the laser is consumed in\nheating the metal and melting it and is also helpful in\ncompensating the heat losses to the surroundings. The\nequation for the energy transport is\nv\n$\nrCpT\n%\nvt\n\u00fe u:V\n$\nrCpT\n%\n\u00bc V:\u00f0kVT\u00de \u00fe q\n(12)\nwhere r is the mixture density, T is the temperature, Cp is the\nspeci\ufb01c heat capacity at constant pressure, t is time and k is\nthe thermal conductivity. The quantities r, Cp and k are\nfunctions of powder layer and liquid metal properties. These\nproperties are functions of solid and liquid metal properties in\nstages of solidi\ufb01cation. During melting in the powder layer,\nthe values of r, Cp, and k are determined by averaging the\nvalues in the liquid and powder phase.\nr \u00bc\n$\n1 % fL\n%\nrp \u00fe fLrL\n(13)\nk \u00bc\n$\n1 % fL\n%\nkp \u00fe fLkL\n(14)\nCp \u00bc 1\nr\n&$\n1 % fL\n%\nrpCpS \u00fe fLrLCpL\n'\n\u00fe Lvam\nvT\n(15)\nIn above equations, fL is the liquid fraction, rL is liquid\nmetal density, kL is thermal conductivity and CpL is the speci\ufb01c\nheat capacity of liquid metal. rp is the powder layer density\nand kp is the powder thermal conductivity. The eq. (15) ap-\nproximates the effective speci\ufb01c heat capacity of the powder\nlayer considering the solideliquid phase change. In Eq. (15),\nCpS is used as the speci\ufb01c heat of solid powder and is usually\nconsidered the same as that of bulk solid. The quantity L is the\nlatent heat of phase change, and am is the mass fraction given\nas\nam \u00bc 1\n2\n$\nfLrL %\n$\n1 % fL\n%\nrp\n%\n$\nfLrL \u00fe\n$\n1 % fL\n%\nrp\n%\n(16)\nThe liquid fraction fL is calculated as\nfL \u00bc\n8\n>\n>\n>\n<\n>\n>\n>\n:\n0\nT % TS\nTL % TS\n1\nT < TS\nTS + T + TL\nT > TL\n(17)\nIn Eq. (17), TS and TL are solidus and liquidus temperatures\nof the material. In the solid domain as well as the solidifying\nmaterial, the values of r, cp, and k to be used in Eq. (12) are\ndetermined using same Eq. (13)e(15), except for using rS and kS\nin place of rP and kP.\n7.4.\nModelling of laser energy\nLPBF process typically uses laser as a heat source to melt the\npowders. It has been also noted that the laser spot has the\nmaximum intensity at its center and it gradually decreases\ntowards the periphery. The laser energy hence is modelled\ngenerally according to the Gaussian distribution and its\nequation is given as:\nq \u00bc 2AP\npR2 exp\n!%2r2\nR2\n\"\n(18)\nwhere P is laser power, r is radial distance from a point on\npowder bed surface to the center of laser spot, R is the effec-\ntive radius, A is laser energy absorptance of material.\n7.5.\nNumerical modelling of LPBF process\nAM has brought a change in how things were done from the\nbeginning of designing and getting the parts to life and in\n\ufb01elds of innovations. AM has revolutionized many industries\nby decreasing the cost and manufacturing complex compo-\nnents [1,2,7]. In the design step, the designers are accompa-\nnied by the latest software available in the market. The\nj o u r n a l o f m a t e r i a l s r e s e a r c h a n d t e c h n o l o g y 2 0 2 2 ; 2 0 : 2 1 0 9 e2 1 7 2\n2153",
              "evidence_type": "text",
              "label": "\u03b5x \u00bc vu\nvx; \u03b5y \u00bc vv\nvy; \u03b5z \u00bc vw\nvz\n(6)\ngxy \u00bc vu\nvy \u00fe vv\nvx; gyz \u00bc vv\nvz \u00fe vw\nvy;",
              "node_id": "egn_evidence_c26e3e27fff9",
              "page": 45,
              "paper_id": "paper_04",
              "section_id": "paper_04_section_laser"
            },
            {
              "chunk_id": null,
              "direct_quotation": true,
              "evidence_strength": "strong",
              "evidence_text": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
              "evidence_type": "equation",
              "label": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
              "node_id": "egn_evidence_5ebb44e56f14",
              "page": 45,
              "paper_id": "paper_04",
              "section_id": "paper_04_section_laser"
            }
          ],
          "governance_summary": {
            "accepted_materialized": true,
            "active": true,
            "graph_version_introduced": "engineering_graph_v0001",
            "lifecycle_status": "verified",
            "verification_status": "verified"
          },
          "graph_edges": [
            {
              "active": true,
              "attributes": {
                "quantity_role": "output"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_069eb87fbada",
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "HAS_OUTPUT",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_quantity_04a4260b8286",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "quantity_role": "input"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_57fdb44ab019",
              "evidence_ids": [
                "ev_36c674723786"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "HAS_INPUT",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_quantity_6fbe33d754d3",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "quantity_role": "variable"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_8a2cba5a36d4",
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "HAS_INPUT",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_quantity_7bdc62e5000f",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "quantity_role": "variable"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_287339715ffd",
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "HAS_INPUT",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_quantity_8c292d8756d0",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "quantity_role": "parameter"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_1b3d07beb435",
              "evidence_ids": [
                "ev_36c674723786"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "HAS_INPUT",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_quantity_bf55541cf2b7",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_caec484deae7",
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "APPLIES_TO_MATERIAL",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_material_2318a070805c",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_81015644f805",
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "APPLIES_TO_MATERIAL",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_material_796b6551c500",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "condition_bucket": "assumptions"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_e64d7d56f0cb",
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "REQUIRES_CONDITION",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_condition_732c5bd81281",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "condition_bucket": "validity_conditions"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_015d2036d1cb",
              "evidence_ids": [
                "ev_36c674723786"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "REQUIRES_CONDITION",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_condition_fd8f0960ceac",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_b78d8c6eb062",
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "HAS_PROCEDURE",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_procedure_c0a043a1e3ba",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_355cd216043b",
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "VERIFIED_BY",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_verification_70221b115658",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_da0c1876064b",
              "evidence_ids": [
                "ev_36c674723786"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "DERIVED_FROM",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_evidence_5ebb44e56f14",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_b96d4b66c8ac",
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "DERIVED_FROM",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_evidence_8ac4cfa64132",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_ae81d53e1cb7",
              "evidence_ids": [
                "ev_b329ac8bd3ff"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "DERIVED_FROM",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_evidence_c26e3e27fff9",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_a826c224d22c",
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_7c978ebcd06c",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_section_0474c8fcdf71",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_826595c772cd",
              "evidence_ids": [
                "ev_36c674723786"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_evidence_5ebb44e56f14",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_section_0474c8fcdf71",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_a6c6f860b2a1",
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_evidence_8ac4cfa64132",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_section_0474c8fcdf71",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_0ef851fc7f44",
              "evidence_ids": [
                "ev_b329ac8bd3ff"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_evidence_c26e3e27fff9",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_section_0474c8fcdf71",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_c6ce4c18f422",
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_section_0474c8fcdf71",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "target_node_id": "egn_paper_4d39aa0cc2d9",
              "verification_status": "verified"
            }
          ],
          "graph_nodes": [
            {
              "active": true,
              "attributes": {
                "condition_type": "assumption",
                "directly_extracted": true,
                "structured_range": null,
                "support_annotation": {
                  "confidence": null,
                  "field_path": "assumptions",
                  "label": "direct",
                  "rationale": null,
                  "supporting_evidence_ids": [
                    "ev_ec181d3c5827"
                  ],
                  "warning": null
                }
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "Gaussian beam profile",
              "lifecycle_status": "verified",
              "node_id": "egn_condition_732c5bd81281",
              "node_type": "Condition",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "condition_type": "validity_condition",
                "directly_extracted": false,
                "structured_range": null,
                "support_annotation": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "synthetic valid under steady state",
              "lifecycle_status": "verified",
              "node_id": "egn_condition_fd8f0960ceac",
              "node_type": "Condition",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "applicable_regimes": [
                  "Source-scoped context involving laser absorption"
                ],
                "canonical_equation_key": null,
                "field_support_annotations": [
                  {
                    "confidence": "moderate",
                    "field_path": "purpose",
                    "label": "inferred",
                    "rationale": "Purpose is inferred from the equation name and packet evidence.",
                    "supporting_evidence_ids": [
                      "ev_ec181d3c5827",
                      "ev_b329ac8bd3ff",
                      "ev_36c674723786"
                    ],
                    "warning": "Inferred Builder field. Non-authoritative until later review."
                  },
                  {
                    "confidence": "moderate",
                    "field_path": "implementation_procedure",
                    "label": "inferred",
                    "rationale": "Implementation steps are derived from the equation text and explicit packet inputs without adding unsupported scientific claims.",
                    "supporting_evidence_ids": [
                      "ev_ec181d3c5827",
                      "ev_b329ac8bd3ff",
                      "ev_36c674723786"
                    ],
                    "warning": "Inferred Builder field. Non-authoritative until later review."
                  },
                  {
                    "confidence": null,
                    "field_path": "invalidity_conditions",
                    "label": "unknown",
                    "rationale": null,
                    "supporting_evidence_ids": [
                      "ev_ec181d3c5827"
                    ],
                    "warning": null
                  },
                  {
                    "confidence": "moderate",
                    "field_path": "physical_meaning",
                    "label": "inferred",
                    "rationale": "Physical meaning is inferred cautiously from the explicitly listed phenomena in the packet.",
                    "supporting_evidence_ids": [
                      "ev_ec181d3c5827",
                      "ev_b329ac8bd3ff",
                      "ev_36c674723786"
                    ],
                    "warning": "Inferred Builder field. Non-authoritative until later review."
                  },
                  {
                    "confidence": null,
                    "field_path": "assumptions",
                    "label": "direct",
                    "rationale": null,
                    "supporting_evidence_ids": [
                      "ev_ec181d3c5827"
                    ],
                    "warning": null
                  },
                  {
                    "confidence": "moderate",
                    "field_path": "applicable_regimes",
                    "label": "inferred",
                    "rationale": "Applicability is limited to the source-scoped phenomena named in the packet; no broader material or regime range is introduced.",
                    "supporting_evidence_ids": [
                      "ev_ec181d3c5827",
                      "ev_b329ac8bd3ff",
                      "ev_36c674723786"
                    ],
                    "warning": "Inferred Builder field. Non-authoritative until later review."
                  }
                ],
                "normalized_equation": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
                "original_equation": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
                "physical_meaning": "Represents the source-scoped behavior associated with laser absorption.",
                "purpose": "Computes or represents gaussian laser heat source.",
                "record_type": "model"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "Gaussian laser heat source",
              "lifecycle_status": "verified",
              "node_id": "egn_eqmodel_7c978ebcd06c",
              "node_type": "EquationModel",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "chunk_id": null,
                "direct_quotation": true,
                "evidence_strength": "strong",
                "evidence_text": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
                "evidence_type": "equation",
                "page": 45,
                "paper_id": "paper_04",
                "section_id": "paper_04_section_laser"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
              "lifecycle_status": "verified",
              "node_id": "egn_evidence_5ebb44e56f14",
              "node_type": "Evidence",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "chunk_id": null,
                "direct_quotation": false,
                "evidence_strength": "moderate",
                "evidence_text": "Laser intensity is maximum at the center and is generally modeled by a Gaussian distribution.",
                "evidence_type": "paraphrase",
                "page": 45,
                "paper_id": "paper_04",
                "section_id": "paper_04_section_laser"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "Laser intensity is maximum at the center and is generally modeled by a Gaussian ",
              "lifecycle_status": "verified",
              "node_id": "egn_evidence_8ac4cfa64132",
              "node_type": "Evidence",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "chunk_id": null,
                "direct_quotation": true,
                "evidence_strength": "moderate",
                "evidence_text": "\u03b5x \u00bc vu\nvx; \u03b5y \u00bc vv\nvy; \u03b5z \u00bc vw\nvz\n(6)\ngxy \u00bc vu\nvy \u00fe vv\nvx; gyz \u00bc vv\nvz \u00fe vw\nvy; gzx \u00bc vw\nvx \u00fe vu\nvz\n(7)\nwhere u, v and w represent the displacements along the x, y\nand z direction. \u03b5x, \u03b5y and \u03b5z represents the normal strains in x,\ny and z directions respectively and gxy, gyz and gzx represents\nthe shear strain in xy, yz, and zx planes respectively. The\nthermal strains are considered to be equal in three directions\nconsidering isotropic material. The sum of the incremental\nplastic strain, incremental thermal strain and incremental\nelastic strain gives the increment of the total strain, which is\nrepresented as\nfd\u03b5g \u00bc\n&\nd\u03b5t'\n\u00fe fd\u03b5pg \u00fe fd\u03b5eg\n(8)\nThe incremental stress can be mathematically represented\naccording to the Prandtl-Reuss \ufb02ow rule and Von-Mises yield\ncriteria as,\nfdsg \u00bc\n(\nDep\n)\nfd\u03b5g % \u00bdDe*fag\u00f0DT\u00de\n(9)\nwhere\n(\nDep\n)\n\u00bc\n \n\u00bdDe* % \u00bdDe*\n#vf\nvs\n*#vf\nvs\n*T\n\u00bdD\u03b5*\n1\n3G \u00fe ET\n!\n(10)\nwhere \u00bdDe* is the elasticity matrix consisting of mechanical\nproperties like Poisson\u2019s ratio m and Young\u2019s Modulus E (GPa),\nET is the local slope between stress and plastic strain of the\nparticular material, G represents the shear modulus (GPa) and\na is the thermal expansion. The \ufb01rst part of the equation of\n\u00bdDep* is due to the elastic response of the material or recovery\nof elastic response when the materials in the plastic zone. The\nsecond term of the equation is due to the plastic \ufb02ow of ma-\nterial, which is zero when the material is elastic zone only.\nThe mechanical boundary conditions in modeling and real\npractical cases are very similar.\n7.3.\nGoverning equation for thermo \ufb02uid analysis\nAccording to Mishra and Kumar [411], The governing equation\nof the analysis take into account the mass, momentum and\nenergy transport in the powder and in the solid domain. The\nequation to represent the mass transport is\nVu \u00bc 0\n(11)\nwhere u represents the molten metal \ufb02ow velocity vector. All\nthe energy that is given in the form of the laser is consumed in\nheating the metal and melting it and is also helpful in\ncompensating the heat losses to the surroundings. The\nequation for the energy transport is\nv\n$\nrCpT\n%\nvt\n\u00fe u:V\n$\nrCpT\n%\n\u00bc V:\u00f0kVT\u00de \u00fe q\n(12)\nwhere r is the mixture density, T is the temperature, Cp is the\nspeci\ufb01c heat capacity at constant pressure, t is time and k is\nthe thermal conductivity. The quantities r, Cp and k are\nfunctions of powder layer and liquid metal properties. These\nproperties are functions of solid and liquid metal properties in\nstages of solidi\ufb01cation. During melting in the powder layer,\nthe values of r, Cp, and k are determined by averaging the\nvalues in the liquid and powder phase.\nr \u00bc\n$\n1 % fL\n%\nrp \u00fe fLrL\n(13)\nk \u00bc\n$\n1 % fL\n%\nkp \u00fe fLkL\n(14)\nCp \u00bc 1\nr\n&$\n1 % fL\n%\nrpCpS \u00fe fLrLCpL\n'\n\u00fe Lvam\nvT\n(15)\nIn above equations, fL is the liquid fraction, rL is liquid\nmetal density, kL is thermal conductivity and CpL is the speci\ufb01c\nheat capacity of liquid metal. rp is the powder layer density\nand kp is the powder thermal conductivity. The eq. (15) ap-\nproximates the effective speci\ufb01c heat capacity of the powder\nlayer considering the solideliquid phase change. In Eq. (15),\nCpS is used as the speci\ufb01c heat of solid powder and is usually\nconsidered the same as that of bulk solid. The quantity L is the\nlatent heat of phase change, and am is the mass fraction given\nas\nam \u00bc 1\n2\n$\nfLrL %\n$\n1 % fL\n%\nrp\n%\n$\nfLrL \u00fe\n$\n1 % fL\n%\nrp\n%\n(16)\nThe liquid fraction fL is calculated as\nfL \u00bc\n8\n>\n>\n>\n<\n>\n>\n>\n:\n0\nT % TS\nTL % TS\n1\nT < TS\nTS + T + TL\nT > TL\n(17)\nIn Eq. (17), TS and TL are solidus and liquidus temperatures\nof the material. In the solid domain as well as the solidifying\nmaterial, the values of r, cp, and k to be used in Eq. (12) are\ndetermined using same Eq. (13)e(15), except for using rS and kS\nin place of rP and kP.\n7.4.\nModelling of laser energy\nLPBF process typically uses laser as a heat source to melt the\npowders. It has been also noted that the laser spot has the\nmaximum intensity at its center and it gradually decreases\ntowards the periphery. The laser energy hence is modelled\ngenerally according to the Gaussian distribution and its\nequation is given as:\nq \u00bc 2AP\npR2 exp\n!%2r2\nR2\n\"\n(18)\nwhere P is laser power, r is radial distance from a point on\npowder bed surface to the center of laser spot, R is the effec-\ntive radius, A is laser energy absorptance of material.\n7.5.\nNumerical modelling of LPBF process\nAM has brought a change in how things were done from the\nbeginning of designing and getting the parts to life and in\n\ufb01elds of innovations. AM has revolutionized many industries\nby decreasing the cost and manufacturing complex compo-\nnents [1,2,7]. In the design step, the designers are accompa-\nnied by the latest software available in the market. The\nj o u r n a l o f m a t e r i a l s r e s e a r c h a n d t e c h n o l o g y 2 0 2 2 ; 2 0 : 2 1 0 9 e2 1 7 2\n2153",
                "evidence_type": "text",
                "page": 45,
                "paper_id": "paper_04",
                "section_id": "paper_04_section_laser"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_b329ac8bd3ff"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "\u03b5x \u00bc vu\nvx; \u03b5y \u00bc vv\nvy; \u03b5z \u00bc vw\nvz\n(6)\ngxy \u00bc vu\nvy \u00fe vv\nvx; gyz \u00bc vv\nvz \u00fe vw\nvy;",
              "lifecycle_status": "verified",
              "node_id": "egn_evidence_c26e3e27fff9",
              "node_type": "Evidence",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "normalized_identifier": "synthetic_alloy_a",
                "support_annotation": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_198ff0c9a5fe",
                "ev_456eaaef04cc",
                "ev_67424758c2dd",
                "ev_edf47b8724ed"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "SYNTHETIC_ALLOY_A",
              "lifecycle_status": "verified",
              "node_id": "egn_material_2318a070805c",
              "node_type": "Material",
              "provenance": {
                "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
                "controller_decision_id": "synthetic_clean_accept",
                "evidence_ids": [
                  "ev_198ff0c9a5fe",
                  "ev_456eaaef04cc",
                  "ev_67424758c2dd",
                  "ev_edf47b8724ed"
                ],
                "original_builder_proposal_id": "proposal_150a84885fbe",
                "page": 3,
                "paper_id": "paper_03",
                "provenance": {
                  "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 3,
                  "paper_id": "paper_03",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_03_section_model",
                  "section_name": "2. Numerical method",
                  "source_artifact": "outputs/codex_verified/paper_03_verified.json",
                  "source_file": "paper_03_melt_pool_geometry_sph.pdf"
                },
                "reviewed_proposal_id": "proposal_adf0bec59894",
                "section_id": "paper_03_section_model",
                "section_name": "2. Numerical method",
                "source_builder_packet_id": "builder_packet_03f7aac3861d",
                "source_file": "paper_03_melt_pool_geometry_sph.pdf",
                "source_record_id": "ekr_model_0b5075dd641f",
                "verification_result_id": "ver_6e21d17cf49a"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "normalized_identifier": "synthetic_alloy_b",
                "support_annotation": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "SYNTHETIC_ALLOY_B",
              "lifecycle_status": "verified",
              "node_id": "egn_material_796b6551c500",
              "node_type": "Material",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "paper_id": "paper_04",
                "source_file": "paper_04_lpbf_review.pdf"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "paper_04",
              "lifecycle_status": "verified",
              "node_id": "egn_paper_4d39aa0cc2d9",
              "node_type": "Paper",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "steps": [
                  {
                    "instruction": "Collect the source-scoped inputs and parameters needed to evaluate Gaussian laser heat source.",
                    "order": 1,
                    "produced_outputs": [],
                    "required_inputs": [
                      "Gaussian beam profile",
                      "P",
                      "R"
                    ],
                    "supporting_evidence": [
                      "ev_ec181d3c5827",
                      "ev_b329ac8bd3ff",
                      "ev_36c674723786"
                    ],
                    "unit_notes": [],
                    "warnings": [
                      "This step is inferred from the source packet and is not yet authoritative."
                    ]
                  },
                  {
                    "instruction": "Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.",
                    "order": 2,
                    "produced_outputs": [
                      "Gaussian laser heat source"
                    ],
                    "required_inputs": [
                      "Gaussian beam profile",
                      "P",
                      "R"
                    ],
                    "supporting_evidence": [
                      "ev_ec181d3c5827",
                      "ev_b329ac8bd3ff",
                      "ev_36c674723786"
                    ],
                    "unit_notes": [],
                    "warnings": [
                      "Do not assume unsupported units, calibration constants, or validity ranges."
                    ]
                  }
                ],
                "support_annotation": {
                  "confidence": "moderate",
                  "field_path": "implementation_procedure",
                  "label": "inferred",
                  "rationale": "Implementation steps are derived from the equation text and explicit packet inputs without adding unsupported scientific claims.",
                  "supporting_evidence_ids": [
                    "ev_ec181d3c5827",
                    "ev_b329ac8bd3ff",
                    "ev_36c674723786"
                  ],
                  "warning": "Inferred Builder field. Non-authoritative until later review."
                }
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "Gaussian laser heat source procedure",
              "lifecycle_status": "verified",
              "node_id": "egn_procedure_c0a043a1e3ba",
              "node_type": "ImplementationProcedure",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "description": null,
                "role": "output",
                "support_annotation": null,
                "symbol": null,
                "unit": null,
                "value": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "Gaussian laser heat source",
              "lifecycle_status": "verified",
              "node_id": "egn_quantity_04a4260b8286",
              "node_type": "Quantity",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "description": "Synthetic input temperature",
                "role": "input",
                "support_annotation": null,
                "symbol": "T_syn",
                "unit": {
                  "unit_text": "K"
                },
                "value": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "synthetic input temperature",
              "lifecycle_status": "verified",
              "node_id": "egn_quantity_6fbe33d754d3",
              "node_type": "Quantity",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "description": "effective beam radius",
                "role": "variable",
                "support_annotation": null,
                "symbol": "R",
                "unit": null,
                "value": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "effective beam radius",
              "lifecycle_status": "verified",
              "node_id": "egn_quantity_7bdc62e5000f",
              "node_type": "Quantity",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "description": "laser power",
                "role": "variable",
                "support_annotation": null,
                "symbol": "P",
                "unit": null,
                "value": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "laser power",
              "lifecycle_status": "verified",
              "node_id": "egn_quantity_8c292d8756d0",
              "node_type": "Quantity",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "description": "Synthetic parameter",
                "role": "parameter",
                "support_annotation": null,
                "symbol": "C_syn",
                "unit": {
                  "unit_text": "1"
                },
                "value": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "synthetic coefficient",
              "lifecycle_status": "verified",
              "node_id": "egn_quantity_bf55541cf2b7",
              "node_type": "Quantity",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "page": 45,
                "paper_id": "paper_04",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "7.4 Modelling of laser energy",
              "lifecycle_status": "verified",
              "node_id": "egn_section_0474c8fcdf71",
              "node_type": "Section",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "missing_information": [
                  "BOUNDARY_CONDITION: No boundary conditions information is documented in the Builder record.",
                  "INITIAL_CONDITION: No initial conditions information is documented in the Builder record.",
                  "INVALIDITY: The Builder record does not identify unsupported regimes or invalidity conditions.",
                  "MATERIAL_APPLICABILITY: No material applicability claim is documented by the Builder.",
                  "NUMERICAL: The equation contains division-like structure, but no numerical caveats are documented.",
                  "UNIT: No explicit unit text is available in the Builder record.",
                  "VALIDITY_RANGE: No explicit validity range is documented by the Builder."
                ],
                "overall_status": "verified",
                "overall_summary": "Important scientific information remains incomplete; under_review is recommended.",
                "recommended_lifecycle_status": "verified",
                "requested_revisions": [
                  "Add numerical stability or singularity notes if relevant.",
                  "Document known unsupported regimes or state that they remain unknown."
                ],
                "verification_id": "ver_470a8383d82b"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_36c674723786",
                "ev_b329ac8bd3ff",
                "ev_ec181d3c5827"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "verified",
              "lifecycle_status": "verified",
              "node_id": "egn_verification_70221b115658",
              "node_type": "VerificationResult",
              "provenance": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "schema_version": "phase3a5.graph_node.v1",
              "source_record_ids": [
                "ekr_model_d0658de95faa"
              ],
              "verification_status": "verified"
            }
          ],
          "implementation_procedure": [
            {
              "instruction": "Collect the source-scoped inputs and parameters needed to evaluate Gaussian laser heat source.",
              "order": 1,
              "produced_outputs": [],
              "required_inputs": [
                "Gaussian beam profile",
                "P",
                "R"
              ],
              "supporting_evidence": [
                "ev_ec181d3c5827",
                "ev_b329ac8bd3ff",
                "ev_36c674723786"
              ],
              "unit_notes": [],
              "warnings": [
                "This step is inferred from the source packet and is not yet authoritative."
              ]
            },
            {
              "instruction": "Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.",
              "order": 2,
              "produced_outputs": [
                "Gaussian laser heat source"
              ],
              "required_inputs": [
                "Gaussian beam profile",
                "P",
                "R"
              ],
              "supporting_evidence": [
                "ev_ec181d3c5827",
                "ev_b329ac8bd3ff",
                "ev_36c674723786"
              ],
              "unit_notes": [],
              "warnings": [
                "Do not assume unsupported units, calibration constants, or validity ranges."
              ]
            }
          ],
          "initial_conditions": [],
          "invalidity_conditions": [],
          "missing_information": [],
          "model_family": "model",
          "numerical_considerations": [
            "Do not assume unsupported units, calibration constants, or validity ranges.",
            "This step is inferred from the source packet and is not yet authoritative."
          ],
          "outputs": [
            {
              "description": null,
              "label": "Gaussian laser heat source",
              "node_id": "egn_quantity_04a4260b8286",
              "role": "output",
              "support_annotation": null,
              "symbol": null,
              "unit": null,
              "value": null
            }
          ],
          "parameters": [
            {
              "description": "Synthetic parameter",
              "label": "synthetic coefficient",
              "node_id": "egn_quantity_bf55541cf2b7",
              "role": "parameter",
              "support_annotation": null,
              "symbol": "C_syn",
              "unit": {
                "unit_text": "1"
              },
              "value": null
            }
          ],
          "physical_meaning": "Represents the source-scoped behavior associated with laser absorption.",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "purpose": "Computes or represents gaussian laser heat source.",
          "query_id": "engr_query_7ece3e5e3d19",
          "required_inputs": [
            {
              "description": "Synthetic input temperature",
              "label": "synthetic input temperature",
              "node_id": "egn_quantity_6fbe33d754d3",
              "role": "input",
              "support_annotation": null,
              "symbol": "T_syn",
              "unit": {
                "unit_text": "K"
              },
              "value": null
            }
          ],
          "schema_version": "phase3b1.support_bundle.v1",
          "score_breakdown": {
            "component_scores": {
              "evidence_completeness": 1.0,
              "governance_eligibility": 1.0,
              "implementation_availability": 0.5,
              "input_output_match": 1.0,
              "lexical_relevance": 0.53397,
              "material_applicability_match": 1.0,
              "operating_condition_match": 0.5,
              "provenance_completeness": 0.857143,
              "regime_match": 0.5,
              "target_quantity_match": 0.0,
              "verification_quality": 1.0
            },
            "matched_fields": {
              "inputs": [
                "effective beam radius",
                "laser power"
              ],
              "materials": [
                "synthetic_alloy_b"
              ],
              "regimes": [],
              "target_quantities": []
            },
            "total_score": 0.611654,
            "unmatched_query_constraints": [
              "heat source"
            ]
          },
          "target_quantities": [
            "Gaussian laser heat source"
          ],
          "traceability": {
            "edge_traceability": {
              "ege_015d2036d1cb": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_069eb87fbada": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_0ef851fc7f44": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_1b3d07beb435": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_287339715ffd": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_355cd216043b": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_57fdb44ab019": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_81015644f805": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_826595c772cd": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_8a2cba5a36d4": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_a6c6f860b2a1": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_a826c224d22c": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_ae81d53e1cb7": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_b78d8c6eb062": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_b96d4b66c8ac": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_c6ce4c18f422": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_caec484deae7": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_da0c1876064b": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "ege_e64d7d56f0cb": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              }
            },
            "node_traceability": {
              "egn_condition_732c5bd81281": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_condition_fd8f0960ceac": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_eqmodel_7c978ebcd06c": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_evidence_5ebb44e56f14": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_evidence_8ac4cfa64132": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_evidence_c26e3e27fff9": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_material_2318a070805c": {
                "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
                "controller_decision_id": "synthetic_clean_accept",
                "evidence_ids": [
                  "ev_198ff0c9a5fe",
                  "ev_456eaaef04cc",
                  "ev_67424758c2dd",
                  "ev_edf47b8724ed"
                ],
                "original_builder_proposal_id": "proposal_150a84885fbe",
                "page": 3,
                "paper_id": "paper_03",
                "provenance": {
                  "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 3,
                  "paper_id": "paper_03",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_03_section_model",
                  "section_name": "2. Numerical method",
                  "source_artifact": "outputs/codex_verified/paper_03_verified.json",
                  "source_file": "paper_03_melt_pool_geometry_sph.pdf"
                },
                "reviewed_proposal_id": "proposal_adf0bec59894",
                "section_id": "paper_03_section_model",
                "section_name": "2. Numerical method",
                "source_builder_packet_id": "builder_packet_03f7aac3861d",
                "source_file": "paper_03_melt_pool_geometry_sph.pdf",
                "source_record_id": "ekr_model_0b5075dd641f",
                "verification_result_id": "ver_6e21d17cf49a"
              },
              "egn_material_796b6551c500": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_paper_4d39aa0cc2d9": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_procedure_c0a043a1e3ba": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_quantity_04a4260b8286": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_quantity_6fbe33d754d3": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_quantity_7bdc62e5000f": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_quantity_8c292d8756d0": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_quantity_bf55541cf2b7": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_section_0474c8fcdf71": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              },
              "egn_verification_70221b115658": {
                "chunk_id": null,
                "controller_decision_id": "synthetic_multi_node_accept",
                "evidence_ids": [
                  "ev_36c674723786",
                  "ev_b329ac8bd3ff",
                  "ev_ec181d3c5827"
                ],
                "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
                "page": 45,
                "paper_id": "paper_04",
                "provenance": {
                  "chunk_id": null,
                  "created_at": "2026-07-21T23:29:22Z",
                  "extracting_actor": "phase3a2.builder_prototype.v1",
                  "page": 45,
                  "paper_id": "paper_04",
                  "schema_version": "phase3a1.v1",
                  "section_id": "paper_04_section_laser",
                  "section_name": "7.4 Modelling of laser energy",
                  "source_artifact": "outputs/codex_verified/paper_04_verified.json",
                  "source_file": "paper_04_lpbf_review.pdf"
                },
                "reviewed_proposal_id": "proposal_1fb5f45e554a",
                "section_id": "paper_04_section_laser",
                "section_name": "7.4 Modelling of laser energy",
                "source_builder_packet_id": "builder_packet_8d862c637a8b",
                "source_file": "paper_04_lpbf_review.pdf",
                "source_record_id": "ekr_model_d0658de95faa",
                "verification_result_id": "ver_470a8383d82b"
              }
            }
          },
          "units": [
            "1",
            "K"
          ],
          "validity_conditions": [
            {
              "condition_type": "validity_condition",
              "directly_extracted": false,
              "label": "synthetic valid under steady state",
              "node_id": "egn_condition_fd8f0960ceac",
              "structured_range": null,
              "support_annotation": null
            }
          ],
          "validity_ranges": [],
          "variables": [
            {
              "description": "laser power",
              "label": "laser power",
              "node_id": "egn_quantity_8c292d8756d0",
              "role": "variable",
              "support_annotation": null,
              "symbol": "P",
              "unit": null,
              "value": null
            },
            {
              "description": "effective beam radius",
              "label": "effective beam radius",
              "node_id": "egn_quantity_7bdc62e5000f",
              "role": "variable",
              "support_annotation": null,
              "symbol": "R",
              "unit": null,
              "value": null
            }
          ],
          "verification_summary": {
            "label": "verified",
            "missing_information": [
              "BOUNDARY_CONDITION: No boundary conditions information is documented in the Builder record.",
              "INITIAL_CONDITION: No initial conditions information is documented in the Builder record.",
              "INVALIDITY: The Builder record does not identify unsupported regimes or invalidity conditions.",
              "MATERIAL_APPLICABILITY: No material applicability claim is documented by the Builder.",
              "NUMERICAL: The equation contains division-like structure, but no numerical caveats are documented.",
              "UNIT: No explicit unit text is available in the Builder record.",
              "VALIDITY_RANGE: No explicit validity range is documented by the Builder."
            ],
            "node_id": "egn_verification_70221b115658",
            "overall_status": "verified",
            "overall_summary": "Important scientific information remains incomplete; under_review is recommended.",
            "recommended_lifecycle_status": "verified",
            "requested_revisions": [
              "Add numerical stability or singularity notes if relevant.",
              "Document known unsupported regimes or state that they remain unknown."
            ],
            "verification_id": "ver_470a8383d82b"
          },
          "warnings": []
        }
      ],
      "timing": {
        "elapsed_seconds": 0.087646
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
  "approved_support_bundles": [
    {
      "alternatives": [],
      "applicability_judgment": {
        "classification": "applicable",
        "disqualifying_conditions": [],
        "evidence_ids": [
          "egn_evidence_8ac4cfa64132",
          "egn_evidence_c26e3e27fff9",
          "egn_evidence_5ebb44e56f14"
        ],
        "reasons": [
          "Candidate explicitly applies to requested material SYNTHETIC_ALLOY_B."
        ],
        "warnings": []
      },
      "applicable_materials": [
        {
          "label": "SYNTHETIC_ALLOY_A",
          "node_id": "egn_material_2318a070805c",
          "normalized_identifier": "synthetic_alloy_a",
          "support_annotation": null
        },
        {
          "label": "SYNTHETIC_ALLOY_B",
          "node_id": "egn_material_796b6551c500",
          "normalized_identifier": "synthetic_alloy_b",
          "support_annotation": null
        }
      ],
      "applicable_regimes": [
        "Source-scoped context involving laser absorption"
      ],
      "assumptions": [
        {
          "condition_type": "assumption",
          "directly_extracted": true,
          "label": "Gaussian beam profile",
          "node_id": "egn_condition_732c5bd81281",
          "structured_range": null,
          "support_annotation": {
            "confidence": null,
            "field_path": "assumptions",
            "label": "direct",
            "rationale": null,
            "supporting_evidence_ids": [
              "ev_ec181d3c5827"
            ],
            "warning": null
          }
        }
      ],
      "boundary_conditions": [],
      "bundle_id": "engr_bundle_1a1bdc617c19",
      "calibration_requirements": [],
      "candidate_name": "Gaussian laser heat source",
      "candidate_node_id": "egn_eqmodel_7c978ebcd06c",
      "candidate_record_id": "ekr_model_d0658de95faa",
      "equation": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
      "evidence": [
        {
          "chunk_id": null,
          "direct_quotation": false,
          "evidence_strength": "moderate",
          "evidence_text": "Laser intensity is maximum at the center and is generally modeled by a Gaussian distribution.",
          "evidence_type": "paraphrase",
          "label": "Laser intensity is maximum at the center and is generally modeled by a Gaussian ",
          "node_id": "egn_evidence_8ac4cfa64132",
          "page": 45,
          "paper_id": "paper_04",
          "section_id": "paper_04_section_laser"
        },
        {
          "chunk_id": null,
          "direct_quotation": true,
          "evidence_strength": "moderate",
          "evidence_text": "\u03b5x \u00bc vu\nvx; \u03b5y \u00bc vv\nvy; \u03b5z \u00bc vw\nvz\n(6)\ngxy \u00bc vu\nvy \u00fe vv\nvx; gyz \u00bc vv\nvz \u00fe vw\nvy; gzx \u00bc vw\nvx \u00fe vu\nvz\n(7)\nwhere u, v and w represent the displacements along the x, y\nand z direction. \u03b5x, \u03b5y and \u03b5z represents the normal strains in x,\ny and z directions respectively and gxy, gyz and gzx represents\nthe shear strain in xy, yz, and zx planes respectively. The\nthermal strains are considered to be equal in three directions\nconsidering isotropic material. The sum of the incremental\nplastic strain, incremental thermal strain and incremental\nelastic strain gives the increment of the total strain, which is\nrepresented as\nfd\u03b5g \u00bc\n&\nd\u03b5t'\n\u00fe fd\u03b5pg \u00fe fd\u03b5eg\n(8)\nThe incremental stress can be mathematically represented\naccording to the Prandtl-Reuss \ufb02ow rule and Von-Mises yield\ncriteria as,\nfdsg \u00bc\n(\nDep\n)\nfd\u03b5g % \u00bdDe*fag\u00f0DT\u00de\n(9)\nwhere\n(\nDep\n)\n\u00bc\n \n\u00bdDe* % \u00bdDe*\n#vf\nvs\n*#vf\nvs\n*T\n\u00bdD\u03b5*\n1\n3G \u00fe ET\n!\n(10)\nwhere \u00bdDe* is the elasticity matrix consisting of mechanical\nproperties like Poisson\u2019s ratio m and Young\u2019s Modulus E (GPa),\nET is the local slope between stress and plastic strain of the\nparticular material, G represents the shear modulus (GPa) and\na is the thermal expansion. The \ufb01rst part of the equation of\n\u00bdDep* is due to the elastic response of the material or recovery\nof elastic response when the materials in the plastic zone. The\nsecond term of the equation is due to the plastic \ufb02ow of ma-\nterial, which is zero when the material is elastic zone only.\nThe mechanical boundary conditions in modeling and real\npractical cases are very similar.\n7.3.\nGoverning equation for thermo \ufb02uid analysis\nAccording to Mishra and Kumar [411], The governing equation\nof the analysis take into account the mass, momentum and\nenergy transport in the powder and in the solid domain. The\nequation to represent the mass transport is\nVu \u00bc 0\n(11)\nwhere u represents the molten metal \ufb02ow velocity vector. All\nthe energy that is given in the form of the laser is consumed in\nheating the metal and melting it and is also helpful in\ncompensating the heat losses to the surroundings. The\nequation for the energy transport is\nv\n$\nrCpT\n%\nvt\n\u00fe u:V\n$\nrCpT\n%\n\u00bc V:\u00f0kVT\u00de \u00fe q\n(12)\nwhere r is the mixture density, T is the temperature, Cp is the\nspeci\ufb01c heat capacity at constant pressure, t is time and k is\nthe thermal conductivity. The quantities r, Cp and k are\nfunctions of powder layer and liquid metal properties. These\nproperties are functions of solid and liquid metal properties in\nstages of solidi\ufb01cation. During melting in the powder layer,\nthe values of r, Cp, and k are determined by averaging the\nvalues in the liquid and powder phase.\nr \u00bc\n$\n1 % fL\n%\nrp \u00fe fLrL\n(13)\nk \u00bc\n$\n1 % fL\n%\nkp \u00fe fLkL\n(14)\nCp \u00bc 1\nr\n&$\n1 % fL\n%\nrpCpS \u00fe fLrLCpL\n'\n\u00fe Lvam\nvT\n(15)\nIn above equations, fL is the liquid fraction, rL is liquid\nmetal density, kL is thermal conductivity and CpL is the speci\ufb01c\nheat capacity of liquid metal. rp is the powder layer density\nand kp is the powder thermal conductivity. The eq. (15) ap-\nproximates the effective speci\ufb01c heat capacity of the powder\nlayer considering the solideliquid phase change. In Eq. (15),\nCpS is used as the speci\ufb01c heat of solid powder and is usually\nconsidered the same as that of bulk solid. The quantity L is the\nlatent heat of phase change, and am is the mass fraction given\nas\nam \u00bc 1\n2\n$\nfLrL %\n$\n1 % fL\n%\nrp\n%\n$\nfLrL \u00fe\n$\n1 % fL\n%\nrp\n%\n(16)\nThe liquid fraction fL is calculated as\nfL \u00bc\n8\n>\n>\n>\n<\n>\n>\n>\n:\n0\nT % TS\nTL % TS\n1\nT < TS\nTS + T + TL\nT > TL\n(17)\nIn Eq. (17), TS and TL are solidus and liquidus temperatures\nof the material. In the solid domain as well as the solidifying\nmaterial, the values of r, cp, and k to be used in Eq. (12) are\ndetermined using same Eq. (13)e(15), except for using rS and kS\nin place of rP and kP.\n7.4.\nModelling of laser energy\nLPBF process typically uses laser as a heat source to melt the\npowders. It has been also noted that the laser spot has the\nmaximum intensity at its center and it gradually decreases\ntowards the periphery. The laser energy hence is modelled\ngenerally according to the Gaussian distribution and its\nequation is given as:\nq \u00bc 2AP\npR2 exp\n!%2r2\nR2\n\"\n(18)\nwhere P is laser power, r is radial distance from a point on\npowder bed surface to the center of laser spot, R is the effec-\ntive radius, A is laser energy absorptance of material.\n7.5.\nNumerical modelling of LPBF process\nAM has brought a change in how things were done from the\nbeginning of designing and getting the parts to life and in\n\ufb01elds of innovations. AM has revolutionized many industries\nby decreasing the cost and manufacturing complex compo-\nnents [1,2,7]. In the design step, the designers are accompa-\nnied by the latest software available in the market. The\nj o u r n a l o f m a t e r i a l s r e s e a r c h a n d t e c h n o l o g y 2 0 2 2 ; 2 0 : 2 1 0 9 e2 1 7 2\n2153",
          "evidence_type": "text",
          "label": "\u03b5x \u00bc vu\nvx; \u03b5y \u00bc vv\nvy; \u03b5z \u00bc vw\nvz\n(6)\ngxy \u00bc vu\nvy \u00fe vv\nvx; gyz \u00bc vv\nvz \u00fe vw\nvy;",
          "node_id": "egn_evidence_c26e3e27fff9",
          "page": 45,
          "paper_id": "paper_04",
          "section_id": "paper_04_section_laser"
        },
        {
          "chunk_id": null,
          "direct_quotation": true,
          "evidence_strength": "strong",
          "evidence_text": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
          "evidence_type": "equation",
          "label": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
          "node_id": "egn_evidence_5ebb44e56f14",
          "page": 45,
          "paper_id": "paper_04",
          "section_id": "paper_04_section_laser"
        }
      ],
      "governance_summary": {
        "accepted_materialized": true,
        "active": true,
        "graph_version_introduced": "engineering_graph_v0001",
        "lifecycle_status": "verified",
        "verification_status": "verified"
      },
      "graph_edges": [
        {
          "active": true,
          "attributes": {
            "quantity_role": "output"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_069eb87fbada",
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "HAS_OUTPUT",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_quantity_04a4260b8286",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "quantity_role": "input"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_57fdb44ab019",
          "evidence_ids": [
            "ev_36c674723786"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "HAS_INPUT",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_quantity_6fbe33d754d3",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "quantity_role": "variable"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_8a2cba5a36d4",
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "HAS_INPUT",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_quantity_7bdc62e5000f",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "quantity_role": "variable"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_287339715ffd",
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "HAS_INPUT",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_quantity_8c292d8756d0",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "quantity_role": "parameter"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_1b3d07beb435",
          "evidence_ids": [
            "ev_36c674723786"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "HAS_INPUT",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_quantity_bf55541cf2b7",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_caec484deae7",
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "APPLIES_TO_MATERIAL",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_material_2318a070805c",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_81015644f805",
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "APPLIES_TO_MATERIAL",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_material_796b6551c500",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "condition_bucket": "assumptions"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_e64d7d56f0cb",
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "REQUIRES_CONDITION",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_condition_732c5bd81281",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "condition_bucket": "validity_conditions"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_015d2036d1cb",
          "evidence_ids": [
            "ev_36c674723786"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "REQUIRES_CONDITION",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_condition_fd8f0960ceac",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_b78d8c6eb062",
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "HAS_PROCEDURE",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_procedure_c0a043a1e3ba",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_355cd216043b",
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "VERIFIED_BY",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_verification_70221b115658",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_da0c1876064b",
          "evidence_ids": [
            "ev_36c674723786"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "DERIVED_FROM",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_evidence_5ebb44e56f14",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_b96d4b66c8ac",
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "DERIVED_FROM",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_evidence_8ac4cfa64132",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_ae81d53e1cb7",
          "evidence_ids": [
            "ev_b329ac8bd3ff"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "DERIVED_FROM",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_evidence_c26e3e27fff9",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_a826c224d22c",
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_7c978ebcd06c",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_section_0474c8fcdf71",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_826595c772cd",
          "evidence_ids": [
            "ev_36c674723786"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_evidence_5ebb44e56f14",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_section_0474c8fcdf71",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_a6c6f860b2a1",
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_evidence_8ac4cfa64132",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_section_0474c8fcdf71",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_0ef851fc7f44",
          "evidence_ids": [
            "ev_b329ac8bd3ff"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_evidence_c26e3e27fff9",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_section_0474c8fcdf71",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_c6ce4c18f422",
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_section_0474c8fcdf71",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "target_node_id": "egn_paper_4d39aa0cc2d9",
          "verification_status": "verified"
        }
      ],
      "graph_nodes": [
        {
          "active": true,
          "attributes": {
            "condition_type": "assumption",
            "directly_extracted": true,
            "structured_range": null,
            "support_annotation": {
              "confidence": null,
              "field_path": "assumptions",
              "label": "direct",
              "rationale": null,
              "supporting_evidence_ids": [
                "ev_ec181d3c5827"
              ],
              "warning": null
            }
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "Gaussian beam profile",
          "lifecycle_status": "verified",
          "node_id": "egn_condition_732c5bd81281",
          "node_type": "Condition",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "condition_type": "validity_condition",
            "directly_extracted": false,
            "structured_range": null,
            "support_annotation": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "synthetic valid under steady state",
          "lifecycle_status": "verified",
          "node_id": "egn_condition_fd8f0960ceac",
          "node_type": "Condition",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "applicable_regimes": [
              "Source-scoped context involving laser absorption"
            ],
            "canonical_equation_key": null,
            "field_support_annotations": [
              {
                "confidence": "moderate",
                "field_path": "purpose",
                "label": "inferred",
                "rationale": "Purpose is inferred from the equation name and packet evidence.",
                "supporting_evidence_ids": [
                  "ev_ec181d3c5827",
                  "ev_b329ac8bd3ff",
                  "ev_36c674723786"
                ],
                "warning": "Inferred Builder field. Non-authoritative until later review."
              },
              {
                "confidence": "moderate",
                "field_path": "implementation_procedure",
                "label": "inferred",
                "rationale": "Implementation steps are derived from the equation text and explicit packet inputs without adding unsupported scientific claims.",
                "supporting_evidence_ids": [
                  "ev_ec181d3c5827",
                  "ev_b329ac8bd3ff",
                  "ev_36c674723786"
                ],
                "warning": "Inferred Builder field. Non-authoritative until later review."
              },
              {
                "confidence": null,
                "field_path": "invalidity_conditions",
                "label": "unknown",
                "rationale": null,
                "supporting_evidence_ids": [
                  "ev_ec181d3c5827"
                ],
                "warning": null
              },
              {
                "confidence": "moderate",
                "field_path": "physical_meaning",
                "label": "inferred",
                "rationale": "Physical meaning is inferred cautiously from the explicitly listed phenomena in the packet.",
                "supporting_evidence_ids": [
                  "ev_ec181d3c5827",
                  "ev_b329ac8bd3ff",
                  "ev_36c674723786"
                ],
                "warning": "Inferred Builder field. Non-authoritative until later review."
              },
              {
                "confidence": null,
                "field_path": "assumptions",
                "label": "direct",
                "rationale": null,
                "supporting_evidence_ids": [
                  "ev_ec181d3c5827"
                ],
                "warning": null
              },
              {
                "confidence": "moderate",
                "field_path": "applicable_regimes",
                "label": "inferred",
                "rationale": "Applicability is limited to the source-scoped phenomena named in the packet; no broader material or regime range is introduced.",
                "supporting_evidence_ids": [
                  "ev_ec181d3c5827",
                  "ev_b329ac8bd3ff",
                  "ev_36c674723786"
                ],
                "warning": "Inferred Builder field. Non-authoritative until later review."
              }
            ],
            "normalized_equation": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
            "original_equation": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
            "physical_meaning": "Represents the source-scoped behavior associated with laser absorption.",
            "purpose": "Computes or represents gaussian laser heat source.",
            "record_type": "model"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "Gaussian laser heat source",
          "lifecycle_status": "verified",
          "node_id": "egn_eqmodel_7c978ebcd06c",
          "node_type": "EquationModel",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "chunk_id": null,
            "direct_quotation": true,
            "evidence_strength": "strong",
            "evidence_text": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
            "evidence_type": "equation",
            "page": 45,
            "paper_id": "paper_04",
            "section_id": "paper_04_section_laser"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "q=2AP/(\\pi R^2)\\exp(-2r^2/R^2)",
          "lifecycle_status": "verified",
          "node_id": "egn_evidence_5ebb44e56f14",
          "node_type": "Evidence",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "chunk_id": null,
            "direct_quotation": false,
            "evidence_strength": "moderate",
            "evidence_text": "Laser intensity is maximum at the center and is generally modeled by a Gaussian distribution.",
            "evidence_type": "paraphrase",
            "page": 45,
            "paper_id": "paper_04",
            "section_id": "paper_04_section_laser"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "Laser intensity is maximum at the center and is generally modeled by a Gaussian ",
          "lifecycle_status": "verified",
          "node_id": "egn_evidence_8ac4cfa64132",
          "node_type": "Evidence",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "chunk_id": null,
            "direct_quotation": true,
            "evidence_strength": "moderate",
            "evidence_text": "\u03b5x \u00bc vu\nvx; \u03b5y \u00bc vv\nvy; \u03b5z \u00bc vw\nvz\n(6)\ngxy \u00bc vu\nvy \u00fe vv\nvx; gyz \u00bc vv\nvz \u00fe vw\nvy; gzx \u00bc vw\nvx \u00fe vu\nvz\n(7)\nwhere u, v and w represent the displacements along the x, y\nand z direction. \u03b5x, \u03b5y and \u03b5z represents the normal strains in x,\ny and z directions respectively and gxy, gyz and gzx represents\nthe shear strain in xy, yz, and zx planes respectively. The\nthermal strains are considered to be equal in three directions\nconsidering isotropic material. The sum of the incremental\nplastic strain, incremental thermal strain and incremental\nelastic strain gives the increment of the total strain, which is\nrepresented as\nfd\u03b5g \u00bc\n&\nd\u03b5t'\n\u00fe fd\u03b5pg \u00fe fd\u03b5eg\n(8)\nThe incremental stress can be mathematically represented\naccording to the Prandtl-Reuss \ufb02ow rule and Von-Mises yield\ncriteria as,\nfdsg \u00bc\n(\nDep\n)\nfd\u03b5g % \u00bdDe*fag\u00f0DT\u00de\n(9)\nwhere\n(\nDep\n)\n\u00bc\n \n\u00bdDe* % \u00bdDe*\n#vf\nvs\n*#vf\nvs\n*T\n\u00bdD\u03b5*\n1\n3G \u00fe ET\n!\n(10)\nwhere \u00bdDe* is the elasticity matrix consisting of mechanical\nproperties like Poisson\u2019s ratio m and Young\u2019s Modulus E (GPa),\nET is the local slope between stress and plastic strain of the\nparticular material, G represents the shear modulus (GPa) and\na is the thermal expansion. The \ufb01rst part of the equation of\n\u00bdDep* is due to the elastic response of the material or recovery\nof elastic response when the materials in the plastic zone. The\nsecond term of the equation is due to the plastic \ufb02ow of ma-\nterial, which is zero when the material is elastic zone only.\nThe mechanical boundary conditions in modeling and real\npractical cases are very similar.\n7.3.\nGoverning equation for thermo \ufb02uid analysis\nAccording to Mishra and Kumar [411], The governing equation\nof the analysis take into account the mass, momentum and\nenergy transport in the powder and in the solid domain. The\nequation to represent the mass transport is\nVu \u00bc 0\n(11)\nwhere u represents the molten metal \ufb02ow velocity vector. All\nthe energy that is given in the form of the laser is consumed in\nheating the metal and melting it and is also helpful in\ncompensating the heat losses to the surroundings. The\nequation for the energy transport is\nv\n$\nrCpT\n%\nvt\n\u00fe u:V\n$\nrCpT\n%\n\u00bc V:\u00f0kVT\u00de \u00fe q\n(12)\nwhere r is the mixture density, T is the temperature, Cp is the\nspeci\ufb01c heat capacity at constant pressure, t is time and k is\nthe thermal conductivity. The quantities r, Cp and k are\nfunctions of powder layer and liquid metal properties. These\nproperties are functions of solid and liquid metal properties in\nstages of solidi\ufb01cation. During melting in the powder layer,\nthe values of r, Cp, and k are determined by averaging the\nvalues in the liquid and powder phase.\nr \u00bc\n$\n1 % fL\n%\nrp \u00fe fLrL\n(13)\nk \u00bc\n$\n1 % fL\n%\nkp \u00fe fLkL\n(14)\nCp \u00bc 1\nr\n&$\n1 % fL\n%\nrpCpS \u00fe fLrLCpL\n'\n\u00fe Lvam\nvT\n(15)\nIn above equations, fL is the liquid fraction, rL is liquid\nmetal density, kL is thermal conductivity and CpL is the speci\ufb01c\nheat capacity of liquid metal. rp is the powder layer density\nand kp is the powder thermal conductivity. The eq. (15) ap-\nproximates the effective speci\ufb01c heat capacity of the powder\nlayer considering the solideliquid phase change. In Eq. (15),\nCpS is used as the speci\ufb01c heat of solid powder and is usually\nconsidered the same as that of bulk solid. The quantity L is the\nlatent heat of phase change, and am is the mass fraction given\nas\nam \u00bc 1\n2\n$\nfLrL %\n$\n1 % fL\n%\nrp\n%\n$\nfLrL \u00fe\n$\n1 % fL\n%\nrp\n%\n(16)\nThe liquid fraction fL is calculated as\nfL \u00bc\n8\n>\n>\n>\n<\n>\n>\n>\n:\n0\nT % TS\nTL % TS\n1\nT < TS\nTS + T + TL\nT > TL\n(17)\nIn Eq. (17), TS and TL are solidus and liquidus temperatures\nof the material. In the solid domain as well as the solidifying\nmaterial, the values of r, cp, and k to be used in Eq. (12) are\ndetermined using same Eq. (13)e(15), except for using rS and kS\nin place of rP and kP.\n7.4.\nModelling of laser energy\nLPBF process typically uses laser as a heat source to melt the\npowders. It has been also noted that the laser spot has the\nmaximum intensity at its center and it gradually decreases\ntowards the periphery. The laser energy hence is modelled\ngenerally according to the Gaussian distribution and its\nequation is given as:\nq \u00bc 2AP\npR2 exp\n!%2r2\nR2\n\"\n(18)\nwhere P is laser power, r is radial distance from a point on\npowder bed surface to the center of laser spot, R is the effec-\ntive radius, A is laser energy absorptance of material.\n7.5.\nNumerical modelling of LPBF process\nAM has brought a change in how things were done from the\nbeginning of designing and getting the parts to life and in\n\ufb01elds of innovations. AM has revolutionized many industries\nby decreasing the cost and manufacturing complex compo-\nnents [1,2,7]. In the design step, the designers are accompa-\nnied by the latest software available in the market. The\nj o u r n a l o f m a t e r i a l s r e s e a r c h a n d t e c h n o l o g y 2 0 2 2 ; 2 0 : 2 1 0 9 e2 1 7 2\n2153",
            "evidence_type": "text",
            "page": 45,
            "paper_id": "paper_04",
            "section_id": "paper_04_section_laser"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_b329ac8bd3ff"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "\u03b5x \u00bc vu\nvx; \u03b5y \u00bc vv\nvy; \u03b5z \u00bc vw\nvz\n(6)\ngxy \u00bc vu\nvy \u00fe vv\nvx; gyz \u00bc vv\nvz \u00fe vw\nvy;",
          "lifecycle_status": "verified",
          "node_id": "egn_evidence_c26e3e27fff9",
          "node_type": "Evidence",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "normalized_identifier": "synthetic_alloy_a",
            "support_annotation": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_198ff0c9a5fe",
            "ev_456eaaef04cc",
            "ev_67424758c2dd",
            "ev_edf47b8724ed"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "SYNTHETIC_ALLOY_A",
          "lifecycle_status": "verified",
          "node_id": "egn_material_2318a070805c",
          "node_type": "Material",
          "provenance": {
            "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
            "controller_decision_id": "synthetic_clean_accept",
            "evidence_ids": [
              "ev_198ff0c9a5fe",
              "ev_456eaaef04cc",
              "ev_67424758c2dd",
              "ev_edf47b8724ed"
            ],
            "original_builder_proposal_id": "proposal_150a84885fbe",
            "page": 3,
            "paper_id": "paper_03",
            "provenance": {
              "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 3,
              "paper_id": "paper_03",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_03_section_model",
              "section_name": "2. Numerical method",
              "source_artifact": "outputs/codex_verified/paper_03_verified.json",
              "source_file": "paper_03_melt_pool_geometry_sph.pdf"
            },
            "reviewed_proposal_id": "proposal_adf0bec59894",
            "section_id": "paper_03_section_model",
            "section_name": "2. Numerical method",
            "source_builder_packet_id": "builder_packet_03f7aac3861d",
            "source_file": "paper_03_melt_pool_geometry_sph.pdf",
            "source_record_id": "ekr_model_0b5075dd641f",
            "verification_result_id": "ver_6e21d17cf49a"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "normalized_identifier": "synthetic_alloy_b",
            "support_annotation": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "SYNTHETIC_ALLOY_B",
          "lifecycle_status": "verified",
          "node_id": "egn_material_796b6551c500",
          "node_type": "Material",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "paper_id": "paper_04",
            "source_file": "paper_04_lpbf_review.pdf"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "paper_04",
          "lifecycle_status": "verified",
          "node_id": "egn_paper_4d39aa0cc2d9",
          "node_type": "Paper",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "steps": [
              {
                "instruction": "Collect the source-scoped inputs and parameters needed to evaluate Gaussian laser heat source.",
                "order": 1,
                "produced_outputs": [],
                "required_inputs": [
                  "Gaussian beam profile",
                  "P",
                  "R"
                ],
                "supporting_evidence": [
                  "ev_ec181d3c5827",
                  "ev_b329ac8bd3ff",
                  "ev_36c674723786"
                ],
                "unit_notes": [],
                "warnings": [
                  "This step is inferred from the source packet and is not yet authoritative."
                ]
              },
              {
                "instruction": "Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.",
                "order": 2,
                "produced_outputs": [
                  "Gaussian laser heat source"
                ],
                "required_inputs": [
                  "Gaussian beam profile",
                  "P",
                  "R"
                ],
                "supporting_evidence": [
                  "ev_ec181d3c5827",
                  "ev_b329ac8bd3ff",
                  "ev_36c674723786"
                ],
                "unit_notes": [],
                "warnings": [
                  "Do not assume unsupported units, calibration constants, or validity ranges."
                ]
              }
            ],
            "support_annotation": {
              "confidence": "moderate",
              "field_path": "implementation_procedure",
              "label": "inferred",
              "rationale": "Implementation steps are derived from the equation text and explicit packet inputs without adding unsupported scientific claims.",
              "supporting_evidence_ids": [
                "ev_ec181d3c5827",
                "ev_b329ac8bd3ff",
                "ev_36c674723786"
              ],
              "warning": "Inferred Builder field. Non-authoritative until later review."
            }
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "Gaussian laser heat source procedure",
          "lifecycle_status": "verified",
          "node_id": "egn_procedure_c0a043a1e3ba",
          "node_type": "ImplementationProcedure",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "description": null,
            "role": "output",
            "support_annotation": null,
            "symbol": null,
            "unit": null,
            "value": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "Gaussian laser heat source",
          "lifecycle_status": "verified",
          "node_id": "egn_quantity_04a4260b8286",
          "node_type": "Quantity",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "description": "Synthetic input temperature",
            "role": "input",
            "support_annotation": null,
            "symbol": "T_syn",
            "unit": {
              "unit_text": "K"
            },
            "value": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "synthetic input temperature",
          "lifecycle_status": "verified",
          "node_id": "egn_quantity_6fbe33d754d3",
          "node_type": "Quantity",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "description": "effective beam radius",
            "role": "variable",
            "support_annotation": null,
            "symbol": "R",
            "unit": null,
            "value": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "effective beam radius",
          "lifecycle_status": "verified",
          "node_id": "egn_quantity_7bdc62e5000f",
          "node_type": "Quantity",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "description": "laser power",
            "role": "variable",
            "support_annotation": null,
            "symbol": "P",
            "unit": null,
            "value": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "laser power",
          "lifecycle_status": "verified",
          "node_id": "egn_quantity_8c292d8756d0",
          "node_type": "Quantity",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "description": "Synthetic parameter",
            "role": "parameter",
            "support_annotation": null,
            "symbol": "C_syn",
            "unit": {
              "unit_text": "1"
            },
            "value": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "synthetic coefficient",
          "lifecycle_status": "verified",
          "node_id": "egn_quantity_bf55541cf2b7",
          "node_type": "Quantity",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "page": 45,
            "paper_id": "paper_04",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "7.4 Modelling of laser energy",
          "lifecycle_status": "verified",
          "node_id": "egn_section_0474c8fcdf71",
          "node_type": "Section",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "missing_information": [
              "BOUNDARY_CONDITION: No boundary conditions information is documented in the Builder record.",
              "INITIAL_CONDITION: No initial conditions information is documented in the Builder record.",
              "INVALIDITY: The Builder record does not identify unsupported regimes or invalidity conditions.",
              "MATERIAL_APPLICABILITY: No material applicability claim is documented by the Builder.",
              "NUMERICAL: The equation contains division-like structure, but no numerical caveats are documented.",
              "UNIT: No explicit unit text is available in the Builder record.",
              "VALIDITY_RANGE: No explicit validity range is documented by the Builder."
            ],
            "overall_status": "verified",
            "overall_summary": "Important scientific information remains incomplete; under_review is recommended.",
            "recommended_lifecycle_status": "verified",
            "requested_revisions": [
              "Add numerical stability or singularity notes if relevant.",
              "Document known unsupported regimes or state that they remain unknown."
            ],
            "verification_id": "ver_470a8383d82b"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_36c674723786",
            "ev_b329ac8bd3ff",
            "ev_ec181d3c5827"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "verified",
          "lifecycle_status": "verified",
          "node_id": "egn_verification_70221b115658",
          "node_type": "VerificationResult",
          "provenance": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "schema_version": "phase3a5.graph_node.v1",
          "source_record_ids": [
            "ekr_model_d0658de95faa"
          ],
          "verification_status": "verified"
        }
      ],
      "implementation_procedure": [
        {
          "instruction": "Collect the source-scoped inputs and parameters needed to evaluate Gaussian laser heat source.",
          "order": 1,
          "produced_outputs": [],
          "required_inputs": [
            "Gaussian beam profile",
            "P",
            "R"
          ],
          "supporting_evidence": [
            "ev_ec181d3c5827",
            "ev_b329ac8bd3ff",
            "ev_36c674723786"
          ],
          "unit_notes": [],
          "warnings": [
            "This step is inferred from the source packet and is not yet authoritative."
          ]
        },
        {
          "instruction": "Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.",
          "order": 2,
          "produced_outputs": [
            "Gaussian laser heat source"
          ],
          "required_inputs": [
            "Gaussian beam profile",
            "P",
            "R"
          ],
          "supporting_evidence": [
            "ev_ec181d3c5827",
            "ev_b329ac8bd3ff",
            "ev_36c674723786"
          ],
          "unit_notes": [],
          "warnings": [
            "Do not assume unsupported units, calibration constants, or validity ranges."
          ]
        }
      ],
      "initial_conditions": [],
      "invalidity_conditions": [],
      "missing_information": [],
      "model_family": "model",
      "numerical_considerations": [
        "Do not assume unsupported units, calibration constants, or validity ranges.",
        "This step is inferred from the source packet and is not yet authoritative."
      ],
      "outputs": [
        {
          "description": null,
          "label": "Gaussian laser heat source",
          "node_id": "egn_quantity_04a4260b8286",
          "role": "output",
          "support_annotation": null,
          "symbol": null,
          "unit": null,
          "value": null
        }
      ],
      "parameters": [
        {
          "description": "Synthetic parameter",
          "label": "synthetic coefficient",
          "node_id": "egn_quantity_bf55541cf2b7",
          "role": "parameter",
          "support_annotation": null,
          "symbol": "C_syn",
          "unit": {
            "unit_text": "1"
          },
          "value": null
        }
      ],
      "physical_meaning": "Represents the source-scoped behavior associated with laser absorption.",
      "provenance": {
        "chunk_id": null,
        "controller_decision_id": "synthetic_multi_node_accept",
        "evidence_ids": [
          "ev_36c674723786",
          "ev_b329ac8bd3ff",
          "ev_ec181d3c5827"
        ],
        "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
        "page": 45,
        "paper_id": "paper_04",
        "provenance": {
          "chunk_id": null,
          "created_at": "2026-07-21T23:29:22Z",
          "extracting_actor": "phase3a2.builder_prototype.v1",
          "page": 45,
          "paper_id": "paper_04",
          "schema_version": "phase3a1.v1",
          "section_id": "paper_04_section_laser",
          "section_name": "7.4 Modelling of laser energy",
          "source_artifact": "outputs/codex_verified/paper_04_verified.json",
          "source_file": "paper_04_lpbf_review.pdf"
        },
        "reviewed_proposal_id": "proposal_1fb5f45e554a",
        "section_id": "paper_04_section_laser",
        "section_name": "7.4 Modelling of laser energy",
        "source_builder_packet_id": "builder_packet_8d862c637a8b",
        "source_file": "paper_04_lpbf_review.pdf",
        "source_record_id": "ekr_model_d0658de95faa",
        "verification_result_id": "ver_470a8383d82b"
      },
      "purpose": "Computes or represents gaussian laser heat source.",
      "query_id": "engr_query_7ece3e5e3d19",
      "required_inputs": [
        {
          "description": "Synthetic input temperature",
          "label": "synthetic input temperature",
          "node_id": "egn_quantity_6fbe33d754d3",
          "role": "input",
          "support_annotation": null,
          "symbol": "T_syn",
          "unit": {
            "unit_text": "K"
          },
          "value": null
        }
      ],
      "schema_version": "phase3b1.support_bundle.v1",
      "score_breakdown": {
        "component_scores": {
          "evidence_completeness": 1.0,
          "governance_eligibility": 1.0,
          "implementation_availability": 0.5,
          "input_output_match": 1.0,
          "lexical_relevance": 0.53397,
          "material_applicability_match": 1.0,
          "operating_condition_match": 0.5,
          "provenance_completeness": 0.857143,
          "regime_match": 0.5,
          "target_quantity_match": 0.0,
          "verification_quality": 1.0
        },
        "matched_fields": {
          "inputs": [
            "effective beam radius",
            "laser power"
          ],
          "materials": [
            "synthetic_alloy_b"
          ],
          "regimes": [],
          "target_quantities": []
        },
        "total_score": 0.611654,
        "unmatched_query_constraints": [
          "heat source"
        ]
      },
      "target_quantities": [
        "Gaussian laser heat source"
      ],
      "traceability": {
        "edge_traceability": {
          "ege_015d2036d1cb": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_069eb87fbada": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_0ef851fc7f44": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_1b3d07beb435": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_287339715ffd": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_355cd216043b": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_57fdb44ab019": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_81015644f805": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_826595c772cd": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_8a2cba5a36d4": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_a6c6f860b2a1": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_a826c224d22c": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_ae81d53e1cb7": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_b78d8c6eb062": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_b96d4b66c8ac": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_c6ce4c18f422": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_caec484deae7": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_da0c1876064b": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "ege_e64d7d56f0cb": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          }
        },
        "node_traceability": {
          "egn_condition_732c5bd81281": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_condition_fd8f0960ceac": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_eqmodel_7c978ebcd06c": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_evidence_5ebb44e56f14": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_evidence_8ac4cfa64132": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_evidence_c26e3e27fff9": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_material_2318a070805c": {
            "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
            "controller_decision_id": "synthetic_clean_accept",
            "evidence_ids": [
              "ev_198ff0c9a5fe",
              "ev_456eaaef04cc",
              "ev_67424758c2dd",
              "ev_edf47b8724ed"
            ],
            "original_builder_proposal_id": "proposal_150a84885fbe",
            "page": 3,
            "paper_id": "paper_03",
            "provenance": {
              "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 3,
              "paper_id": "paper_03",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_03_section_model",
              "section_name": "2. Numerical method",
              "source_artifact": "outputs/codex_verified/paper_03_verified.json",
              "source_file": "paper_03_melt_pool_geometry_sph.pdf"
            },
            "reviewed_proposal_id": "proposal_adf0bec59894",
            "section_id": "paper_03_section_model",
            "section_name": "2. Numerical method",
            "source_builder_packet_id": "builder_packet_03f7aac3861d",
            "source_file": "paper_03_melt_pool_geometry_sph.pdf",
            "source_record_id": "ekr_model_0b5075dd641f",
            "verification_result_id": "ver_6e21d17cf49a"
          },
          "egn_material_796b6551c500": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_paper_4d39aa0cc2d9": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_procedure_c0a043a1e3ba": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_quantity_04a4260b8286": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_quantity_6fbe33d754d3": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_quantity_7bdc62e5000f": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_quantity_8c292d8756d0": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_quantity_bf55541cf2b7": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_section_0474c8fcdf71": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          },
          "egn_verification_70221b115658": {
            "chunk_id": null,
            "controller_decision_id": "synthetic_multi_node_accept",
            "evidence_ids": [
              "ev_36c674723786",
              "ev_b329ac8bd3ff",
              "ev_ec181d3c5827"
            ],
            "original_builder_proposal_id": "proposal_1e2ebd3e30ec",
            "page": 45,
            "paper_id": "paper_04",
            "provenance": {
              "chunk_id": null,
              "created_at": "2026-07-21T23:29:22Z",
              "extracting_actor": "phase3a2.builder_prototype.v1",
              "page": 45,
              "paper_id": "paper_04",
              "schema_version": "phase3a1.v1",
              "section_id": "paper_04_section_laser",
              "section_name": "7.4 Modelling of laser energy",
              "source_artifact": "outputs/codex_verified/paper_04_verified.json",
              "source_file": "paper_04_lpbf_review.pdf"
            },
            "reviewed_proposal_id": "proposal_1fb5f45e554a",
            "section_id": "paper_04_section_laser",
            "section_name": "7.4 Modelling of laser energy",
            "source_builder_packet_id": "builder_packet_8d862c637a8b",
            "source_file": "paper_04_lpbf_review.pdf",
            "source_record_id": "ekr_model_d0658de95faa",
            "verification_result_id": "ver_470a8383d82b"
          }
        }
      },
      "units": [
        "1",
        "K"
      ],
      "validity_conditions": [
        {
          "condition_type": "validity_condition",
          "directly_extracted": false,
          "label": "synthetic valid under steady state",
          "node_id": "egn_condition_fd8f0960ceac",
          "structured_range": null,
          "support_annotation": null
        }
      ],
      "validity_ranges": [],
      "variables": [
        {
          "description": "laser power",
          "label": "laser power",
          "node_id": "egn_quantity_8c292d8756d0",
          "role": "variable",
          "support_annotation": null,
          "symbol": "P",
          "unit": null,
          "value": null
        },
        {
          "description": "effective beam radius",
          "label": "effective beam radius",
          "node_id": "egn_quantity_7bdc62e5000f",
          "role": "variable",
          "support_annotation": null,
          "symbol": "R",
          "unit": null,
          "value": null
        }
      ],
      "verification_summary": {
        "label": "verified",
        "missing_information": [
          "BOUNDARY_CONDITION: No boundary conditions information is documented in the Builder record.",
          "INITIAL_CONDITION: No initial conditions information is documented in the Builder record.",
          "INVALIDITY: The Builder record does not identify unsupported regimes or invalidity conditions.",
          "MATERIAL_APPLICABILITY: No material applicability claim is documented by the Builder.",
          "NUMERICAL: The equation contains division-like structure, but no numerical caveats are documented.",
          "UNIT: No explicit unit text is available in the Builder record.",
          "VALIDITY_RANGE: No explicit validity range is documented by the Builder."
        ],
        "node_id": "egn_verification_70221b115658",
        "overall_status": "verified",
        "overall_summary": "Important scientific information remains incomplete; under_review is recommended.",
        "recommended_lifecycle_status": "verified",
        "requested_revisions": [
          "Add numerical stability or singularity notes if relevant.",
          "Document known unsupported regimes or state that they remain unknown."
        ],
        "verification_id": "ver_470a8383d82b"
      },
      "warnings": []
    }
  ],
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
