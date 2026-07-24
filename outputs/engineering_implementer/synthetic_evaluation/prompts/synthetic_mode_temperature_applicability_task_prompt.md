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
  "packet_id": "engr_impl_request_864516033b81_packet",
  "actor": "phase3c1_engineering_implementer",
  "request": {
    "request_id": "engr_impl_request_864516033b81",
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
    "retrieval_result_id": "engr_result_333cf1dbf34d",
    "retrieval_result_path": "C:\\Users\\pjfam\\agentic_mkg_project\\outputs\\engineering_graph_retrieval\\results\\synthetic_mode_temperature_applicability.json",
    "retrieval_result": {
      "candidates": [
        {
          "applicability_classification": "insufficient_information",
          "candidate_id": "candidate_egn_eqmodel_69bd221f3ab3",
          "candidate_name": "Evaporation recoil force",
          "candidate_node_id": "egn_eqmodel_69bd221f3ab3",
          "candidate_record_id": "ekr_model_0b5075dd641f",
          "component_scores": {
            "evidence_completeness": 1.0,
            "governance_eligibility": 1.0,
            "implementation_availability": 0.5,
            "input_output_match": 0.5,
            "lexical_relevance": 0.365857,
            "material_applicability_match": 1.0,
            "operating_condition_match": 0.0,
            "provenance_completeness": 1.0,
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
            "inputs": [],
            "materials": [
              "synthetic_alloy_a"
            ],
            "regimes": [],
            "target_quantities": []
          },
          "ranking_explanation": "Evaporation recoil force ranked with lexical=0.366, target=0.000, applicability=insufficient_information.",
          "schema_version": "phase3b1.retrieval_candidate.v1",
          "total_score": 0.47744,
          "unmatched_query_constraints": [
            "Applicability evidence is incomplete for at least one requested constraint.",
            "pressure",
            "recoil pressure"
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
            "node_id": "egn_verification_df557599118e",
            "overall_status": "verified",
            "overall_summary": "Important scientific information remains incomplete; under_review is recommended.",
            "recommended_lifecycle_status": "verified",
            "requested_revisions": [
              "Add numerical stability or singularity notes if relevant.",
              "Document known unsupported regimes or state that they remain unknown."
            ],
            "verification_id": "ver_6e21d17cf49a"
          },
          "warnings": [
            "No compatible structured validity range is documented."
          ]
        },
        {
          "applicability_classification": "insufficient_information",
          "candidate_id": "candidate_egn_eqmodel_7c978ebcd06c",
          "candidate_name": "Gaussian laser heat source",
          "candidate_node_id": "egn_eqmodel_7c978ebcd06c",
          "candidate_record_id": "ekr_model_d0658de95faa",
          "component_scores": {
            "evidence_completeness": 1.0,
            "governance_eligibility": 1.0,
            "implementation_availability": 0.5,
            "input_output_match": 0.5,
            "lexical_relevance": 0.05049,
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
            "inputs": [],
            "materials": [
              "synthetic_alloy_a"
            ],
            "regimes": [],
            "target_quantities": []
          },
          "ranking_explanation": "Gaussian laser heat source ranked with lexical=0.050, target=0.000, applicability=insufficient_information.",
          "schema_version": "phase3b1.retrieval_candidate.v1",
          "total_score": 0.41628,
          "unmatched_query_constraints": [
            "Applicability evidence is incomplete for at least one requested constraint.",
            "pressure",
            "recoil pressure"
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
          "warnings": [
            "No compatible structured validity range is documented."
          ]
        }
      ],
      "deterministic_run_signature": "92e2d1226deb550104c5a4ba936d15b5b7a3d7e33eb83bf931cdc391e4994a44",
      "eligible_candidate_count": 2,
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
      "result_id": "engr_result_333cf1dbf34d",
      "retrieval_explanation": "Eligible governed engineering candidates were retrieved with ruled lexical ranking and bounded support-subgraph assembly.",
      "retrieval_mode": "ENGINEERING_HYBRID_RULED",
      "schema_version": "phase3b1.retrieval_result.v1",
      "support_bundles": [
        {
          "alternatives": [],
          "applicability_judgment": {
            "classification": "insufficient_information",
            "disqualifying_conditions": [],
            "evidence_ids": [
              "egn_evidence_ec1edba53067",
              "egn_evidence_8a33b824308c",
              "egn_evidence_b5304394449d",
              "egn_evidence_e80154f01045"
            ],
            "reasons": [
              "Candidate explicitly applies to requested material SYNTHETIC_ALLOY_A."
            ],
            "warnings": [
              "No compatible structured validity range is documented."
            ]
          },
          "applicable_materials": [
            {
              "label": "SYNTHETIC_ALLOY_A",
              "node_id": "egn_material_2318a070805c",
              "normalized_identifier": "synthetic_alloy_a",
              "support_annotation": null
            }
          ],
          "applicable_regimes": [
            "Source-scoped context involving recoil pressure",
            "Source-scoped context involving keyhole formation"
          ],
          "assumptions": [
            {
              "condition_type": "assumption",
              "directly_extracted": true,
              "label": "surface particle exposed to evaporation",
              "node_id": "egn_condition_e5e1cdd9096a",
              "structured_range": null,
              "support_annotation": {
                "confidence": null,
                "field_path": "assumptions",
                "label": "direct",
                "rationale": null,
                "supporting_evidence_ids": [
                  "ev_67424758c2dd"
                ],
                "warning": null
              }
            }
          ],
          "boundary_conditions": [
            {
              "condition_type": "boundary_condition",
              "directly_extracted": true,
              "label": "synthetic boundary condition",
              "node_id": "egn_condition_c5d14786c9fc",
              "structured_range": null,
              "support_annotation": null
            }
          ],
          "bundle_id": "engr_bundle_258374a3451f",
          "calibration_requirements": [],
          "candidate_name": "Evaporation recoil force",
          "candidate_node_id": "egn_eqmodel_69bd221f3ab3",
          "candidate_record_id": "ekr_model_0b5075dd641f",
          "equation": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
          "evidence": [
            {
              "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
              "direct_quotation": false,
              "evidence_strength": "moderate",
              "evidence_text": "An additional force per unit mass associated with recoil pressure is included in the momentum equation.",
              "evidence_type": "paraphrase",
              "label": "An additional force per unit mass associated with recoil pressure is included in",
              "node_id": "egn_evidence_ec1edba53067",
              "page": 3,
              "paper_id": "paper_03",
              "section_id": "paper_03_section_model"
            },
            {
              "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
              "direct_quotation": true,
              "evidence_strength": "moderate",
              "evidence_text": "380 \nM. Afrasiabi  et al. / Procedia CIRP 113 (2022) 378\u2013384\n! \u02d9\u03c1i\n\" \u2248\u03c1i\n#\nj\n\u239b\u239c\u239c\u239c\u239c\u239c\u239dvi j + 2\u03b4 h c0\n\u00af\u03c1ij rij\n|ri \u2212r j|2 + \u03b72\n\u239e\u239f\u239f\u239f\u239f\u239f\u23a0\u00b7 \u2207Wij Vj\n(5)\n! \u02d9vi\n\" \u2248\n#\nj\n\u22121\n\u03c1i\n* p j\n\u0393i\n+ pi\n\u0393 j\n+\n\u2207Wij V j +\n(6)\n#\nj\n1\n\u03c1i\n* 2\u00b5i\u00b5j\n\u00b5i + \u00b5 j\n+\n\u03c0ij\u2207Wij Vj + g + 1\n\u03c1i\nbi\n! \u02d9Ti\n\" \u2248\n#\nj\n1\ncp \u03c1i\n* \u00b5i\u00b5j\n\u00b5i + \u00b5 j\n+ mi\n\u03c1 j\n\u03c0ij vji \u00b7 \u2207Wij +\n(7)\n#\nj\n1\ncp \u03c1i\n* 4kik j\nki + k j\n+ mi\n\u03c1j\nTij\nrij\n|ri \u2212r j|2 + \u03b72 \u00b7 \u2207Wij\nin which \u03c0i j = 2(nD + 2) (vij \u00b7 rij) / |r j \u2212ri|2 with nD be-\ning the dimension factor and \u2022ij = \u2022i \u2212\u2022 j for abbreviation,\n\u0393i = ,\nj V jWi j is a renormalization coe\ufb03cient broadly used in\nSPH free surface problems, and \u03b4 = 0.0001 a smoothing param-\neter for the \u03b4\u2013SPH scheme of Antuono et al. [10]. The SPH ker-\nnel W is considered to be a Wendland quintic kernel [23] with\nthe smoothing length h. In Eq. (7), a small parameter \u03b7 = 0.1h\nis inserted in the denominator to prevent the fraction from sin-\ngularity. Please note that an adaptation of Cleary\u2019s multi-phase\nSPH scheme [24] has been used for discretizing the Laplace\noperator in the heat transfer equation.\nSurface tension and thermo-capillary forces play a pivotal\nrole in modeling LPBF processes as they signi\ufb01cantly a\ufb00ect the\ngeometry of the melt pool. See in [25] for the experimental evi-\ndence. In this work, the surface tension model follows the con-\ntinuum surface force (CSF) formulation of Brackbill et al. [26],\ncombined with a tangential term expressing the Marangoni ef-\nfect suggested by Tong and Browne [27]. Previous studies such\nas [18] and [22] have already demonstrated the successful adop-\ntion of this approach in an SPH framework to simulate LPBF\nprocesses.\nThe recoil pressure induced by the evaporation process oc-\ncurring at the surface of a melt pool is the main mechanism\nof keyhole generation during laser during laser-metal process-\ning. Semak and Matsunawa [28] demonstrated this behavior by\nperforming a theoretical analysis. In order to account for this\ncrucial e\ufb00ect within the present simulation framework, an ad-\nditional force per unit mass associated with the recoil pressure,\n\u02c6p, is included in the momentum equation of particle i as:\nFevap\ni\n= \u22121\nmi\n\u02c6pi(T) Ai ni\n(8)\nwherein Ai is the surface area of particle i, ni its surface nor-\nmal, and the temperature-dependent recoil pressure term \u02c6p(T)\nis similar to what [25] and [19] used in LPBF simulations, cal-\nculated from:\n\u02c6pi(T) = 0.54 Pa exp\n-\n\u2212HvMm\nR\n* 1\nT \u22121\nTv\n./\ni\n(9)\nwhere Pa is the ambient pressure, Hv the enthalpy of evapora-\ntion, Mm the molar weight, R the molar gas constant, and Tv the\nboiling temperature. This term acts on the SPH particle located\non the melt pool surface.\n3. Results and discussion\nThe test case studied here pertains to a single-track laser\npowder bed fusion of Inconel\u00ae 718, with the material data from\n[19] (see Tab. 1). A three-dimensional SPH model of this pro-\ncess was built by taking one powder layer of uniformly-spaced\nmaterial grains with a diameter of 30 \u00b5m deposited on a \ufb01xed\n390\u00d7210\u00d750 mm solid substrate. The resulting initial packing\ndensity of the homogeneous powder bed is roughly 52%. Fig. 2\nshows the geometry and initial con\ufb01guration of this problem.\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc65\ud835\udc65\ud835\udc65\ud835\udc65= 390 \u00b5m\n2 \ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc66\ud835\udc66\ud835\udc66\ud835\udc66= 210 \u00b5m\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc67\ud835\udc67\ud835\udc67\ud835\udc67= 50 \u00b5m\n2 \ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\nLaser\nFig. 2. Initial con\ufb01guration of the 3D LPBF simulation.\nA total of approx. 76k SPH particles were used to discretize\nthe entire computational domain, leading to medium resolution\nwith a regular particle spacing of 4.38 \u00b5m. As mentioned in\nthe previous section, we consider a Wendland quintic function\nwith a smoothing length of h = 1.2dx for the SPH kernel in all\nsimulations. Due to numerical stability reasons, h has a larger\nmagnitude of 1.8dx for surface and molten particles. Please also\nnote that the validation of the present SPH code has been carried\nout by several analytical and experimental benchmark tests in\nour previous publications [17, 22, 29, 30, 31], hence will not be\nrepeated in this short manuscript.\n3.1. E\ufb00ect of recoil pressure\nAs explained in Sec. 2, the recoil pressure induced by the\nevaporation process has a signi\ufb01cant impact on the melt pool\ndynamics. Two LPBF simulations, i.e., with and without recoil\npressure, were carried out to demonstrate this e\ufb00ect. Both test\ncases consider a laser power of P = 200 W with a scan speed\nof v = 1.5 m/s.\nFig. 3 shows the melt pool shape and vertical velocity com-\nponents of these two cases simulated by the present SPH code.\nAccording to the experimental evidence (e.g., see in [32, 25]),\nthe recoil pressure deforms the liquid surface by pushing the\nliquid sidewards and leads to deeper penetration of the vapor-\nliquid interface. Comparing the predicted melt pool shapes in\nFig. 3 con\ufb01rms this procedure. On the top row, the magnitude\nand distribution of the vertical velocity component illustrate\nhow the material \ufb02ow in the melt pool can vary signi\ufb01cantly\nwhen the recoil pressure is taken into account. Vapor-induced\nvelocities dominate the process dynamics, heavily pushing the\n\ufb02ow downwards at the front of the melt pool. It can also be seen\nthat the inclusion of recoil pressure in this SPH model produces\nThis is a resupply of March 2023 as the template used in the publication of the original article contained errors. The content of the article has remained unaffected.",
              "evidence_type": "text",
              "label": "380 \nM. Afrasiabi  et al. / Procedia CIRP 113 (2022) 378\u2013384\n! \u02d9\u03c1i\n\" \u2248\u03c1i\n#\nj\n\u239b\u239c\u239c",
              "node_id": "egn_evidence_8a33b824308c",
              "page": 3,
              "paper_id": "paper_03",
              "section_id": "paper_03_section_model"
            },
            {
              "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
              "direct_quotation": true,
              "evidence_strength": "moderate",
              "evidence_text": "with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger",
              "evidence_type": "text",
              "label": "with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due ",
              "node_id": "egn_evidence_b5304394449d",
              "page": 3,
              "paper_id": "paper_03",
              "section_id": "paper_03_section_model"
            },
            {
              "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
              "direct_quotation": true,
              "evidence_strength": "strong",
              "evidence_text": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
              "evidence_type": "equation",
              "label": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
              "node_id": "egn_evidence_e80154f01045",
              "page": 3,
              "paper_id": "paper_03",
              "section_id": "paper_03_section_model"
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
              "edge_id": "ege_9a3f982df2bf",
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "HAS_OUTPUT",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_quantity_6529e033d5d5",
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
              "edge_id": "ege_ad963041a653",
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "HAS_INPUT",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_quantity_819f17b4c079",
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
              "edge_id": "ege_d35b149ff5c1",
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "HAS_INPUT",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_quantity_9cf2c08a706f",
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
              "edge_id": "ege_159b1adafc59",
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "HAS_INPUT",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_quantity_b11099900a7c",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_7c7e54132c8a",
              "evidence_ids": [
                "ev_198ff0c9a5fe",
                "ev_456eaaef04cc",
                "ev_67424758c2dd",
                "ev_edf47b8724ed"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "APPLIES_TO_MATERIAL",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_material_2318a070805c",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "condition_bucket": "initial_conditions"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_ead063760db8",
              "evidence_ids": [
                "ev_198ff0c9a5fe"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "REQUIRES_CONDITION",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_condition_0b816f04dce7",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {
                "condition_bucket": "boundary_conditions"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_06e16c1592ae",
              "evidence_ids": [
                "ev_198ff0c9a5fe"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "REQUIRES_CONDITION",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_condition_c5d14786c9fc",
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
              "edge_id": "ege_84f3fab8ea6b",
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "REQUIRES_CONDITION",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_condition_e5e1cdd9096a",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_58282fe6597c",
              "evidence_ids": [
                "ev_198ff0c9a5fe",
                "ev_456eaaef04cc",
                "ev_67424758c2dd",
                "ev_edf47b8724ed"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "HAS_PROCEDURE",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_procedure_5cfcdbfd97f7",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_3f8a8a866f2c",
              "evidence_ids": [
                "ev_198ff0c9a5fe",
                "ev_456eaaef04cc",
                "ev_67424758c2dd",
                "ev_edf47b8724ed"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "VERIFIED_BY",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_verification_df557599118e",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_5dbbe1bdbf88",
              "evidence_ids": [
                "ev_456eaaef04cc"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "DERIVED_FROM",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_evidence_8a33b824308c",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_c2355734cedb",
              "evidence_ids": [
                "ev_198ff0c9a5fe"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "DERIVED_FROM",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_evidence_b5304394449d",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_4a9eb0aba507",
              "evidence_ids": [
                "ev_edf47b8724ed"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "DERIVED_FROM",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_evidence_e80154f01045",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_6f3911afbad0",
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "DERIVED_FROM",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_evidence_ec1edba53067",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_374446d9b6d6",
              "evidence_ids": [
                "ev_198ff0c9a5fe",
                "ev_456eaaef04cc",
                "ev_67424758c2dd",
                "ev_edf47b8724ed"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_eqmodel_69bd221f3ab3",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_section_9e0107f3e021",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_35edf3fe9d36",
              "evidence_ids": [
                "ev_456eaaef04cc"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_evidence_8a33b824308c",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_section_9e0107f3e021",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_bfae93730cb5",
              "evidence_ids": [
                "ev_198ff0c9a5fe"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_evidence_b5304394449d",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_section_9e0107f3e021",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_5f9f60185831",
              "evidence_ids": [
                "ev_edf47b8724ed"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_evidence_e80154f01045",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_section_9e0107f3e021",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_1929f3f77f02",
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_evidence_ec1edba53067",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_section_9e0107f3e021",
              "verification_status": "verified"
            },
            {
              "active": true,
              "attributes": {},
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "edge_id": "ege_153d98a63a36",
              "evidence_ids": [
                "ev_198ff0c9a5fe",
                "ev_456eaaef04cc",
                "ev_67424758c2dd",
                "ev_edf47b8724ed"
              ],
              "introduced_in_version": "engineering_graph_v0001",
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
              "relation": "LOCATED_IN",
              "schema_version": "phase3a5.graph_edge.v1",
              "source_node_id": "egn_section_9e0107f3e021",
              "source_record_ids": [
                "ekr_model_0b5075dd641f"
              ],
              "target_node_id": "egn_paper_4ca8215c37f0",
              "verification_status": "verified"
            }
          ],
          "graph_nodes": [
            {
              "active": true,
              "attributes": {
                "condition_type": "initial_condition",
                "directly_extracted": true,
                "structured_range": null,
                "support_annotation": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_198ff0c9a5fe"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "synthetic initial condition",
              "lifecycle_status": "verified",
              "node_id": "egn_condition_0b816f04dce7",
              "node_type": "Condition",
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
                "condition_type": "boundary_condition",
                "directly_extracted": true,
                "structured_range": null,
                "support_annotation": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_198ff0c9a5fe"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "synthetic boundary condition",
              "lifecycle_status": "verified",
              "node_id": "egn_condition_c5d14786c9fc",
              "node_type": "Condition",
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
                "condition_type": "assumption",
                "directly_extracted": true,
                "structured_range": null,
                "support_annotation": {
                  "confidence": null,
                  "field_path": "assumptions",
                  "label": "direct",
                  "rationale": null,
                  "supporting_evidence_ids": [
                    "ev_67424758c2dd"
                  ],
                  "warning": null
                }
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "surface particle exposed to evaporation",
              "lifecycle_status": "verified",
              "node_id": "egn_condition_e5e1cdd9096a",
              "node_type": "Condition",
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
                "applicable_regimes": [
                  "Source-scoped context involving recoil pressure",
                  "Source-scoped context involving keyhole formation"
                ],
                "canonical_equation_key": null,
                "field_support_annotations": [
                  {
                    "confidence": "moderate",
                    "field_path": "purpose",
                    "label": "inferred",
                    "rationale": "Purpose is inferred from the equation name and packet evidence.",
                    "supporting_evidence_ids": [
                      "ev_67424758c2dd",
                      "ev_456eaaef04cc",
                      "ev_198ff0c9a5fe",
                      "ev_edf47b8724ed"
                    ],
                    "warning": "Inferred Builder field. Non-authoritative until later review."
                  },
                  {
                    "confidence": "moderate",
                    "field_path": "implementation_procedure",
                    "label": "inferred",
                    "rationale": "Implementation steps are derived from the equation text and explicit packet inputs without adding unsupported scientific claims.",
                    "supporting_evidence_ids": [
                      "ev_67424758c2dd",
                      "ev_456eaaef04cc",
                      "ev_198ff0c9a5fe",
                      "ev_edf47b8724ed"
                    ],
                    "warning": "Inferred Builder field. Non-authoritative until later review."
                  },
                  {
                    "confidence": null,
                    "field_path": "invalidity_conditions",
                    "label": "unknown",
                    "rationale": null,
                    "supporting_evidence_ids": [
                      "ev_67424758c2dd"
                    ],
                    "warning": null
                  },
                  {
                    "confidence": "moderate",
                    "field_path": "physical_meaning",
                    "label": "inferred",
                    "rationale": "Physical meaning is inferred cautiously from the explicitly listed phenomena in the packet.",
                    "supporting_evidence_ids": [
                      "ev_67424758c2dd",
                      "ev_456eaaef04cc",
                      "ev_198ff0c9a5fe",
                      "ev_edf47b8724ed"
                    ],
                    "warning": "Inferred Builder field. Non-authoritative until later review."
                  },
                  {
                    "confidence": null,
                    "field_path": "assumptions",
                    "label": "direct",
                    "rationale": null,
                    "supporting_evidence_ids": [
                      "ev_67424758c2dd"
                    ],
                    "warning": null
                  },
                  {
                    "confidence": "moderate",
                    "field_path": "applicable_regimes",
                    "label": "inferred",
                    "rationale": "Applicability is limited to the source-scoped phenomena named in the packet; no broader material or regime range is introduced.",
                    "supporting_evidence_ids": [
                      "ev_67424758c2dd",
                      "ev_456eaaef04cc",
                      "ev_198ff0c9a5fe",
                      "ev_edf47b8724ed"
                    ],
                    "warning": "Inferred Builder field. Non-authoritative until later review."
                  }
                ],
                "normalized_equation": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
                "original_equation": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
                "physical_meaning": "Represents the source-scoped behavior associated with recoil pressure, keyhole formation.",
                "purpose": "Computes or represents evaporation recoil force.",
                "record_type": "model"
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
              "label": "Evaporation recoil force",
              "lifecycle_status": "verified",
              "node_id": "egn_eqmodel_69bd221f3ab3",
              "node_type": "EquationModel",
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
                "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
                "direct_quotation": true,
                "evidence_strength": "moderate",
                "evidence_text": "380 \nM. Afrasiabi  et al. / Procedia CIRP 113 (2022) 378\u2013384\n! \u02d9\u03c1i\n\" \u2248\u03c1i\n#\nj\n\u239b\u239c\u239c\u239c\u239c\u239c\u239dvi j + 2\u03b4 h c0\n\u00af\u03c1ij rij\n|ri \u2212r j|2 + \u03b72\n\u239e\u239f\u239f\u239f\u239f\u239f\u23a0\u00b7 \u2207Wij Vj\n(5)\n! \u02d9vi\n\" \u2248\n#\nj\n\u22121\n\u03c1i\n* p j\n\u0393i\n+ pi\n\u0393 j\n+\n\u2207Wij V j +\n(6)\n#\nj\n1\n\u03c1i\n* 2\u00b5i\u00b5j\n\u00b5i + \u00b5 j\n+\n\u03c0ij\u2207Wij Vj + g + 1\n\u03c1i\nbi\n! \u02d9Ti\n\" \u2248\n#\nj\n1\ncp \u03c1i\n* \u00b5i\u00b5j\n\u00b5i + \u00b5 j\n+ mi\n\u03c1 j\n\u03c0ij vji \u00b7 \u2207Wij +\n(7)\n#\nj\n1\ncp \u03c1i\n* 4kik j\nki + k j\n+ mi\n\u03c1j\nTij\nrij\n|ri \u2212r j|2 + \u03b72 \u00b7 \u2207Wij\nin which \u03c0i j = 2(nD + 2) (vij \u00b7 rij) / |r j \u2212ri|2 with nD be-\ning the dimension factor and \u2022ij = \u2022i \u2212\u2022 j for abbreviation,\n\u0393i = ,\nj V jWi j is a renormalization coe\ufb03cient broadly used in\nSPH free surface problems, and \u03b4 = 0.0001 a smoothing param-\neter for the \u03b4\u2013SPH scheme of Antuono et al. [10]. The SPH ker-\nnel W is considered to be a Wendland quintic kernel [23] with\nthe smoothing length h. In Eq. (7), a small parameter \u03b7 = 0.1h\nis inserted in the denominator to prevent the fraction from sin-\ngularity. Please note that an adaptation of Cleary\u2019s multi-phase\nSPH scheme [24] has been used for discretizing the Laplace\noperator in the heat transfer equation.\nSurface tension and thermo-capillary forces play a pivotal\nrole in modeling LPBF processes as they signi\ufb01cantly a\ufb00ect the\ngeometry of the melt pool. See in [25] for the experimental evi-\ndence. In this work, the surface tension model follows the con-\ntinuum surface force (CSF) formulation of Brackbill et al. [26],\ncombined with a tangential term expressing the Marangoni ef-\nfect suggested by Tong and Browne [27]. Previous studies such\nas [18] and [22] have already demonstrated the successful adop-\ntion of this approach in an SPH framework to simulate LPBF\nprocesses.\nThe recoil pressure induced by the evaporation process oc-\ncurring at the surface of a melt pool is the main mechanism\nof keyhole generation during laser during laser-metal process-\ning. Semak and Matsunawa [28] demonstrated this behavior by\nperforming a theoretical analysis. In order to account for this\ncrucial e\ufb00ect within the present simulation framework, an ad-\nditional force per unit mass associated with the recoil pressure,\n\u02c6p, is included in the momentum equation of particle i as:\nFevap\ni\n= \u22121\nmi\n\u02c6pi(T) Ai ni\n(8)\nwherein Ai is the surface area of particle i, ni its surface nor-\nmal, and the temperature-dependent recoil pressure term \u02c6p(T)\nis similar to what [25] and [19] used in LPBF simulations, cal-\nculated from:\n\u02c6pi(T) = 0.54 Pa exp\n-\n\u2212HvMm\nR\n* 1\nT \u22121\nTv\n./\ni\n(9)\nwhere Pa is the ambient pressure, Hv the enthalpy of evapora-\ntion, Mm the molar weight, R the molar gas constant, and Tv the\nboiling temperature. This term acts on the SPH particle located\non the melt pool surface.\n3. Results and discussion\nThe test case studied here pertains to a single-track laser\npowder bed fusion of Inconel\u00ae 718, with the material data from\n[19] (see Tab. 1). A three-dimensional SPH model of this pro-\ncess was built by taking one powder layer of uniformly-spaced\nmaterial grains with a diameter of 30 \u00b5m deposited on a \ufb01xed\n390\u00d7210\u00d750 mm solid substrate. The resulting initial packing\ndensity of the homogeneous powder bed is roughly 52%. Fig. 2\nshows the geometry and initial con\ufb01guration of this problem.\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc65\ud835\udc65\ud835\udc65\ud835\udc65= 390 \u00b5m\n2 \ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc66\ud835\udc66\ud835\udc66\ud835\udc66= 210 \u00b5m\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc67\ud835\udc67\ud835\udc67\ud835\udc67= 50 \u00b5m\n2 \ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\nLaser\nFig. 2. Initial con\ufb01guration of the 3D LPBF simulation.\nA total of approx. 76k SPH particles were used to discretize\nthe entire computational domain, leading to medium resolution\nwith a regular particle spacing of 4.38 \u00b5m. As mentioned in\nthe previous section, we consider a Wendland quintic function\nwith a smoothing length of h = 1.2dx for the SPH kernel in all\nsimulations. Due to numerical stability reasons, h has a larger\nmagnitude of 1.8dx for surface and molten particles. Please also\nnote that the validation of the present SPH code has been carried\nout by several analytical and experimental benchmark tests in\nour previous publications [17, 22, 29, 30, 31], hence will not be\nrepeated in this short manuscript.\n3.1. E\ufb00ect of recoil pressure\nAs explained in Sec. 2, the recoil pressure induced by the\nevaporation process has a signi\ufb01cant impact on the melt pool\ndynamics. Two LPBF simulations, i.e., with and without recoil\npressure, were carried out to demonstrate this e\ufb00ect. Both test\ncases consider a laser power of P = 200 W with a scan speed\nof v = 1.5 m/s.\nFig. 3 shows the melt pool shape and vertical velocity com-\nponents of these two cases simulated by the present SPH code.\nAccording to the experimental evidence (e.g., see in [32, 25]),\nthe recoil pressure deforms the liquid surface by pushing the\nliquid sidewards and leads to deeper penetration of the vapor-\nliquid interface. Comparing the predicted melt pool shapes in\nFig. 3 con\ufb01rms this procedure. On the top row, the magnitude\nand distribution of the vertical velocity component illustrate\nhow the material \ufb02ow in the melt pool can vary signi\ufb01cantly\nwhen the recoil pressure is taken into account. Vapor-induced\nvelocities dominate the process dynamics, heavily pushing the\n\ufb02ow downwards at the front of the melt pool. It can also be seen\nthat the inclusion of recoil pressure in this SPH model produces\nThis is a resupply of March 2023 as the template used in the publication of the original article contained errors. The content of the article has remained unaffected.",
                "evidence_type": "text",
                "page": 3,
                "paper_id": "paper_03",
                "section_id": "paper_03_section_model"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_456eaaef04cc"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "380 \nM. Afrasiabi  et al. / Procedia CIRP 113 (2022) 378\u2013384\n! \u02d9\u03c1i\n\" \u2248\u03c1i\n#\nj\n\u239b\u239c\u239c",
              "lifecycle_status": "verified",
              "node_id": "egn_evidence_8a33b824308c",
              "node_type": "Evidence",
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
                "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
                "direct_quotation": true,
                "evidence_strength": "moderate",
                "evidence_text": "with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger",
                "evidence_type": "text",
                "page": 3,
                "paper_id": "paper_03",
                "section_id": "paper_03_section_model"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_198ff0c9a5fe"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due ",
              "lifecycle_status": "verified",
              "node_id": "egn_evidence_b5304394449d",
              "node_type": "Evidence",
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
                "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
                "direct_quotation": true,
                "evidence_strength": "strong",
                "evidence_text": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
                "evidence_type": "equation",
                "page": 3,
                "paper_id": "paper_03",
                "section_id": "paper_03_section_model"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_edf47b8724ed"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
              "lifecycle_status": "verified",
              "node_id": "egn_evidence_e80154f01045",
              "node_type": "Evidence",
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
                "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
                "direct_quotation": false,
                "evidence_strength": "moderate",
                "evidence_text": "An additional force per unit mass associated with recoil pressure is included in the momentum equation.",
                "evidence_type": "paraphrase",
                "page": 3,
                "paper_id": "paper_03",
                "section_id": "paper_03_section_model"
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "An additional force per unit mass associated with recoil pressure is included in",
              "lifecycle_status": "verified",
              "node_id": "egn_evidence_ec1edba53067",
              "node_type": "Evidence",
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
                "paper_id": "paper_03",
                "source_file": "paper_03_melt_pool_geometry_sph.pdf"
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
              "label": "paper_03",
              "lifecycle_status": "verified",
              "node_id": "egn_paper_4ca8215c37f0",
              "node_type": "Paper",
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
                "steps": [
                  {
                    "instruction": "Collect the source-scoped inputs and parameters needed to evaluate Evaporation recoil force.",
                    "order": 1,
                    "produced_outputs": [],
                    "required_inputs": [
                      "A_i",
                      "p_hat(T)",
                      "surface particle exposed to evaporation",
                      "with a smoothing length of h = 1.2dx for the SPH kernel in all"
                    ],
                    "supporting_evidence": [
                      "ev_67424758c2dd",
                      "ev_456eaaef04cc",
                      "ev_198ff0c9a5fe",
                      "ev_edf47b8724ed"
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
                      "Evaporation recoil force"
                    ],
                    "required_inputs": [
                      "A_i",
                      "p_hat(T)",
                      "surface particle exposed to evaporation",
                      "with a smoothing length of h = 1.2dx for the SPH kernel in all"
                    ],
                    "supporting_evidence": [
                      "ev_67424758c2dd",
                      "ev_456eaaef04cc",
                      "ev_198ff0c9a5fe",
                      "ev_edf47b8724ed"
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
                    "ev_67424758c2dd",
                    "ev_456eaaef04cc",
                    "ev_198ff0c9a5fe",
                    "ev_edf47b8724ed"
                  ],
                  "warning": "Inferred Builder field. Non-authoritative until later review."
                }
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
              "label": "Evaporation recoil force procedure",
              "lifecycle_status": "verified",
              "node_id": "egn_procedure_5cfcdbfd97f7",
              "node_type": "ImplementationProcedure",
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
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "Evaporation recoil force",
              "lifecycle_status": "verified",
              "node_id": "egn_quantity_6529e033d5d5",
              "node_type": "Quantity",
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
                "description": "particle surface area",
                "role": "variable",
                "support_annotation": null,
                "symbol": "A_i",
                "unit": null,
                "value": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "particle surface area",
              "lifecycle_status": "verified",
              "node_id": "egn_quantity_819f17b4c079",
              "node_type": "Quantity",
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
                "description": "with a smoothing length of h = 1.2dx for the SPH kernel in all",
                "role": "variable",
                "support_annotation": null,
                "symbol": null,
                "unit": null,
                "value": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "with a smoothing length of h = 1.2dx for the SPH kernel in all",
              "lifecycle_status": "verified",
              "node_id": "egn_quantity_9cf2c08a706f",
              "node_type": "Quantity",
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
                "description": "temperature-dependent recoil pressure",
                "role": "variable",
                "support_annotation": null,
                "symbol": "p_hat(T)",
                "unit": null,
                "value": null
              },
              "created_at": "2026-07-23T04:50:19Z",
              "created_by": "phase3a5_engineering_graph_materializer",
              "deprecated_in_version": null,
              "evidence_ids": [
                "ev_67424758c2dd"
              ],
              "introduced_in_version": "engineering_graph_v0001",
              "label": "temperature-dependent recoil pressure",
              "lifecycle_status": "verified",
              "node_id": "egn_quantity_b11099900a7c",
              "node_type": "Quantity",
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
                "page": 3,
                "paper_id": "paper_03",
                "section_id": "paper_03_section_model",
                "section_name": "2. Numerical method"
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
              "label": "2. Numerical method",
              "lifecycle_status": "verified",
              "node_id": "egn_section_9e0107f3e021",
              "node_type": "Section",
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
                "verification_id": "ver_6e21d17cf49a"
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
              "label": "verified",
              "lifecycle_status": "verified",
              "node_id": "egn_verification_df557599118e",
              "node_type": "VerificationResult",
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
            }
          ],
          "implementation_procedure": [
            {
              "instruction": "Collect the source-scoped inputs and parameters needed to evaluate Evaporation recoil force.",
              "order": 1,
              "produced_outputs": [],
              "required_inputs": [
                "A_i",
                "p_hat(T)",
                "surface particle exposed to evaporation",
                "with a smoothing length of h = 1.2dx for the SPH kernel in all"
              ],
              "supporting_evidence": [
                "ev_67424758c2dd",
                "ev_456eaaef04cc",
                "ev_198ff0c9a5fe",
                "ev_edf47b8724ed"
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
                "Evaporation recoil force"
              ],
              "required_inputs": [
                "A_i",
                "p_hat(T)",
                "surface particle exposed to evaporation",
                "with a smoothing length of h = 1.2dx for the SPH kernel in all"
              ],
              "supporting_evidence": [
                "ev_67424758c2dd",
                "ev_456eaaef04cc",
                "ev_198ff0c9a5fe",
                "ev_edf47b8724ed"
              ],
              "unit_notes": [],
              "warnings": [
                "Do not assume unsupported units, calibration constants, or validity ranges."
              ]
            }
          ],
          "initial_conditions": [
            {
              "condition_type": "initial_condition",
              "directly_extracted": true,
              "label": "synthetic initial condition",
              "node_id": "egn_condition_0b816f04dce7",
              "structured_range": null,
              "support_annotation": null
            }
          ],
          "invalidity_conditions": [],
          "missing_information": [
            "Applicability evidence is incomplete for at least one requested constraint."
          ],
          "model_family": "model",
          "numerical_considerations": [
            "Do not assume unsupported units, calibration constants, or validity ranges.",
            "This step is inferred from the source packet and is not yet authoritative."
          ],
          "outputs": [
            {
              "description": null,
              "label": "Evaporation recoil force",
              "node_id": "egn_quantity_6529e033d5d5",
              "role": "output",
              "support_annotation": null,
              "symbol": null,
              "unit": null,
              "value": null
            }
          ],
          "parameters": [],
          "physical_meaning": "Represents the source-scoped behavior associated with recoil pressure, keyhole formation.",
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
          "purpose": "Computes or represents evaporation recoil force.",
          "query_id": "engr_query_d2ac052135cf",
          "required_inputs": [],
          "schema_version": "phase3b1.support_bundle.v1",
          "score_breakdown": {
            "component_scores": {
              "evidence_completeness": 1.0,
              "governance_eligibility": 1.0,
              "implementation_availability": 0.5,
              "input_output_match": 0.5,
              "lexical_relevance": 0.365857,
              "material_applicability_match": 1.0,
              "operating_condition_match": 0.0,
              "provenance_completeness": 1.0,
              "regime_match": 0.5,
              "target_quantity_match": 0.0,
              "verification_quality": 1.0
            },
            "matched_fields": {
              "inputs": [],
              "materials": [
                "synthetic_alloy_a"
              ],
              "regimes": [],
              "target_quantities": []
            },
            "total_score": 0.47744,
            "unmatched_query_constraints": [
              "Applicability evidence is incomplete for at least one requested constraint.",
              "pressure",
              "recoil pressure"
            ]
          },
          "target_quantities": [
            "Evaporation recoil force"
          ],
          "traceability": {
            "edge_traceability": {
              "ege_06e16c1592ae": {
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
              "ege_153d98a63a36": {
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
              "ege_159b1adafc59": {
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
              "ege_1929f3f77f02": {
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
              "ege_35edf3fe9d36": {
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
              "ege_374446d9b6d6": {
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
              "ege_3f8a8a866f2c": {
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
              "ege_4a9eb0aba507": {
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
              "ege_58282fe6597c": {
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
              "ege_5dbbe1bdbf88": {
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
              "ege_5f9f60185831": {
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
              "ege_6f3911afbad0": {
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
              "ege_7c7e54132c8a": {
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
              "ege_84f3fab8ea6b": {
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
              "ege_9a3f982df2bf": {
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
              "ege_ad963041a653": {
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
              "ege_bfae93730cb5": {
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
              "ege_c2355734cedb": {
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
              "ege_d35b149ff5c1": {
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
              "ege_ead063760db8": {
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
              }
            },
            "node_traceability": {
              "egn_condition_0b816f04dce7": {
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
              "egn_condition_c5d14786c9fc": {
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
              "egn_condition_e5e1cdd9096a": {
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
              "egn_eqmodel_69bd221f3ab3": {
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
              "egn_evidence_8a33b824308c": {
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
              "egn_evidence_b5304394449d": {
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
              "egn_evidence_e80154f01045": {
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
              "egn_evidence_ec1edba53067": {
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
              "egn_paper_4ca8215c37f0": {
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
              "egn_procedure_5cfcdbfd97f7": {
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
              "egn_quantity_6529e033d5d5": {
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
              "egn_quantity_819f17b4c079": {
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
              "egn_quantity_9cf2c08a706f": {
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
              "egn_quantity_b11099900a7c": {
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
              "egn_section_9e0107f3e021": {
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
              "egn_verification_df557599118e": {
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
              }
            }
          },
          "units": [],
          "validity_conditions": [],
          "validity_ranges": [],
          "variables": [
            {
              "description": "temperature-dependent recoil pressure",
              "label": "temperature-dependent recoil pressure",
              "node_id": "egn_quantity_b11099900a7c",
              "role": "variable",
              "support_annotation": null,
              "symbol": "p_hat(T)",
              "unit": null,
              "value": null
            },
            {
              "description": "particle surface area",
              "label": "particle surface area",
              "node_id": "egn_quantity_819f17b4c079",
              "role": "variable",
              "support_annotation": null,
              "symbol": "A_i",
              "unit": null,
              "value": null
            },
            {
              "description": "with a smoothing length of h = 1.2dx for the SPH kernel in all",
              "label": "with a smoothing length of h = 1.2dx for the SPH kernel in all",
              "node_id": "egn_quantity_9cf2c08a706f",
              "role": "variable",
              "support_annotation": null,
              "symbol": null,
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
            "node_id": "egn_verification_df557599118e",
            "overall_status": "verified",
            "overall_summary": "Important scientific information remains incomplete; under_review is recommended.",
            "recommended_lifecycle_status": "verified",
            "requested_revisions": [
              "Add numerical stability or singularity notes if relevant.",
              "Document known unsupported regimes or state that they remain unknown."
            ],
            "verification_id": "ver_6e21d17cf49a"
          },
          "warnings": [
            "No compatible structured validity range is documented."
          ]
        },
        {
          "alternatives": [],
          "applicability_judgment": {
            "classification": "insufficient_information",
            "disqualifying_conditions": [],
            "evidence_ids": [
              "egn_evidence_8ac4cfa64132",
              "egn_evidence_c26e3e27fff9",
              "egn_evidence_5ebb44e56f14"
            ],
            "reasons": [
              "Candidate explicitly applies to requested material SYNTHETIC_ALLOY_A."
            ],
            "warnings": [
              "No compatible structured validity range is documented."
            ]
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
          "bundle_id": "engr_bundle_d8aff0ac20eb",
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
          "missing_information": [
            "Applicability evidence is incomplete for at least one requested constraint."
          ],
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
          "query_id": "engr_query_d2ac052135cf",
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
              "input_output_match": 0.5,
              "lexical_relevance": 0.05049,
              "material_applicability_match": 1.0,
              "operating_condition_match": 0.5,
              "provenance_completeness": 0.857143,
              "regime_match": 0.5,
              "target_quantity_match": 0.0,
              "verification_quality": 1.0
            },
            "matched_fields": {
              "inputs": [],
              "materials": [
                "synthetic_alloy_a"
              ],
              "regimes": [],
              "target_quantities": []
            },
            "total_score": 0.41628,
            "unmatched_query_constraints": [
              "Applicability evidence is incomplete for at least one requested constraint.",
              "pressure",
              "recoil pressure"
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
          "warnings": [
            "No compatible structured validity range is documented."
          ]
        }
      ],
      "timing": {
        "elapsed_seconds": 0.084426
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
        "classification": "insufficient_information",
        "disqualifying_conditions": [],
        "evidence_ids": [
          "egn_evidence_ec1edba53067",
          "egn_evidence_8a33b824308c",
          "egn_evidence_b5304394449d",
          "egn_evidence_e80154f01045"
        ],
        "reasons": [
          "Candidate explicitly applies to requested material SYNTHETIC_ALLOY_A."
        ],
        "warnings": [
          "No compatible structured validity range is documented."
        ]
      },
      "applicable_materials": [
        {
          "label": "SYNTHETIC_ALLOY_A",
          "node_id": "egn_material_2318a070805c",
          "normalized_identifier": "synthetic_alloy_a",
          "support_annotation": null
        }
      ],
      "applicable_regimes": [
        "Source-scoped context involving recoil pressure",
        "Source-scoped context involving keyhole formation"
      ],
      "assumptions": [
        {
          "condition_type": "assumption",
          "directly_extracted": true,
          "label": "surface particle exposed to evaporation",
          "node_id": "egn_condition_e5e1cdd9096a",
          "structured_range": null,
          "support_annotation": {
            "confidence": null,
            "field_path": "assumptions",
            "label": "direct",
            "rationale": null,
            "supporting_evidence_ids": [
              "ev_67424758c2dd"
            ],
            "warning": null
          }
        }
      ],
      "boundary_conditions": [
        {
          "condition_type": "boundary_condition",
          "directly_extracted": true,
          "label": "synthetic boundary condition",
          "node_id": "egn_condition_c5d14786c9fc",
          "structured_range": null,
          "support_annotation": null
        }
      ],
      "bundle_id": "engr_bundle_258374a3451f",
      "calibration_requirements": [],
      "candidate_name": "Evaporation recoil force",
      "candidate_node_id": "egn_eqmodel_69bd221f3ab3",
      "candidate_record_id": "ekr_model_0b5075dd641f",
      "equation": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
      "evidence": [
        {
          "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
          "direct_quotation": false,
          "evidence_strength": "moderate",
          "evidence_text": "An additional force per unit mass associated with recoil pressure is included in the momentum equation.",
          "evidence_type": "paraphrase",
          "label": "An additional force per unit mass associated with recoil pressure is included in",
          "node_id": "egn_evidence_ec1edba53067",
          "page": 3,
          "paper_id": "paper_03",
          "section_id": "paper_03_section_model"
        },
        {
          "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
          "direct_quotation": true,
          "evidence_strength": "moderate",
          "evidence_text": "380 \nM. Afrasiabi  et al. / Procedia CIRP 113 (2022) 378\u2013384\n! \u02d9\u03c1i\n\" \u2248\u03c1i\n#\nj\n\u239b\u239c\u239c\u239c\u239c\u239c\u239dvi j + 2\u03b4 h c0\n\u00af\u03c1ij rij\n|ri \u2212r j|2 + \u03b72\n\u239e\u239f\u239f\u239f\u239f\u239f\u23a0\u00b7 \u2207Wij Vj\n(5)\n! \u02d9vi\n\" \u2248\n#\nj\n\u22121\n\u03c1i\n* p j\n\u0393i\n+ pi\n\u0393 j\n+\n\u2207Wij V j +\n(6)\n#\nj\n1\n\u03c1i\n* 2\u00b5i\u00b5j\n\u00b5i + \u00b5 j\n+\n\u03c0ij\u2207Wij Vj + g + 1\n\u03c1i\nbi\n! \u02d9Ti\n\" \u2248\n#\nj\n1\ncp \u03c1i\n* \u00b5i\u00b5j\n\u00b5i + \u00b5 j\n+ mi\n\u03c1 j\n\u03c0ij vji \u00b7 \u2207Wij +\n(7)\n#\nj\n1\ncp \u03c1i\n* 4kik j\nki + k j\n+ mi\n\u03c1j\nTij\nrij\n|ri \u2212r j|2 + \u03b72 \u00b7 \u2207Wij\nin which \u03c0i j = 2(nD + 2) (vij \u00b7 rij) / |r j \u2212ri|2 with nD be-\ning the dimension factor and \u2022ij = \u2022i \u2212\u2022 j for abbreviation,\n\u0393i = ,\nj V jWi j is a renormalization coe\ufb03cient broadly used in\nSPH free surface problems, and \u03b4 = 0.0001 a smoothing param-\neter for the \u03b4\u2013SPH scheme of Antuono et al. [10]. The SPH ker-\nnel W is considered to be a Wendland quintic kernel [23] with\nthe smoothing length h. In Eq. (7), a small parameter \u03b7 = 0.1h\nis inserted in the denominator to prevent the fraction from sin-\ngularity. Please note that an adaptation of Cleary\u2019s multi-phase\nSPH scheme [24] has been used for discretizing the Laplace\noperator in the heat transfer equation.\nSurface tension and thermo-capillary forces play a pivotal\nrole in modeling LPBF processes as they signi\ufb01cantly a\ufb00ect the\ngeometry of the melt pool. See in [25] for the experimental evi-\ndence. In this work, the surface tension model follows the con-\ntinuum surface force (CSF) formulation of Brackbill et al. [26],\ncombined with a tangential term expressing the Marangoni ef-\nfect suggested by Tong and Browne [27]. Previous studies such\nas [18] and [22] have already demonstrated the successful adop-\ntion of this approach in an SPH framework to simulate LPBF\nprocesses.\nThe recoil pressure induced by the evaporation process oc-\ncurring at the surface of a melt pool is the main mechanism\nof keyhole generation during laser during laser-metal process-\ning. Semak and Matsunawa [28] demonstrated this behavior by\nperforming a theoretical analysis. In order to account for this\ncrucial e\ufb00ect within the present simulation framework, an ad-\nditional force per unit mass associated with the recoil pressure,\n\u02c6p, is included in the momentum equation of particle i as:\nFevap\ni\n= \u22121\nmi\n\u02c6pi(T) Ai ni\n(8)\nwherein Ai is the surface area of particle i, ni its surface nor-\nmal, and the temperature-dependent recoil pressure term \u02c6p(T)\nis similar to what [25] and [19] used in LPBF simulations, cal-\nculated from:\n\u02c6pi(T) = 0.54 Pa exp\n-\n\u2212HvMm\nR\n* 1\nT \u22121\nTv\n./\ni\n(9)\nwhere Pa is the ambient pressure, Hv the enthalpy of evapora-\ntion, Mm the molar weight, R the molar gas constant, and Tv the\nboiling temperature. This term acts on the SPH particle located\non the melt pool surface.\n3. Results and discussion\nThe test case studied here pertains to a single-track laser\npowder bed fusion of Inconel\u00ae 718, with the material data from\n[19] (see Tab. 1). A three-dimensional SPH model of this pro-\ncess was built by taking one powder layer of uniformly-spaced\nmaterial grains with a diameter of 30 \u00b5m deposited on a \ufb01xed\n390\u00d7210\u00d750 mm solid substrate. The resulting initial packing\ndensity of the homogeneous powder bed is roughly 52%. Fig. 2\nshows the geometry and initial con\ufb01guration of this problem.\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc65\ud835\udc65\ud835\udc65\ud835\udc65= 390 \u00b5m\n2 \ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc66\ud835\udc66\ud835\udc66\ud835\udc66= 210 \u00b5m\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc67\ud835\udc67\ud835\udc67\ud835\udc67= 50 \u00b5m\n2 \ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\nLaser\nFig. 2. Initial con\ufb01guration of the 3D LPBF simulation.\nA total of approx. 76k SPH particles were used to discretize\nthe entire computational domain, leading to medium resolution\nwith a regular particle spacing of 4.38 \u00b5m. As mentioned in\nthe previous section, we consider a Wendland quintic function\nwith a smoothing length of h = 1.2dx for the SPH kernel in all\nsimulations. Due to numerical stability reasons, h has a larger\nmagnitude of 1.8dx for surface and molten particles. Please also\nnote that the validation of the present SPH code has been carried\nout by several analytical and experimental benchmark tests in\nour previous publications [17, 22, 29, 30, 31], hence will not be\nrepeated in this short manuscript.\n3.1. E\ufb00ect of recoil pressure\nAs explained in Sec. 2, the recoil pressure induced by the\nevaporation process has a signi\ufb01cant impact on the melt pool\ndynamics. Two LPBF simulations, i.e., with and without recoil\npressure, were carried out to demonstrate this e\ufb00ect. Both test\ncases consider a laser power of P = 200 W with a scan speed\nof v = 1.5 m/s.\nFig. 3 shows the melt pool shape and vertical velocity com-\nponents of these two cases simulated by the present SPH code.\nAccording to the experimental evidence (e.g., see in [32, 25]),\nthe recoil pressure deforms the liquid surface by pushing the\nliquid sidewards and leads to deeper penetration of the vapor-\nliquid interface. Comparing the predicted melt pool shapes in\nFig. 3 con\ufb01rms this procedure. On the top row, the magnitude\nand distribution of the vertical velocity component illustrate\nhow the material \ufb02ow in the melt pool can vary signi\ufb01cantly\nwhen the recoil pressure is taken into account. Vapor-induced\nvelocities dominate the process dynamics, heavily pushing the\n\ufb02ow downwards at the front of the melt pool. It can also be seen\nthat the inclusion of recoil pressure in this SPH model produces\nThis is a resupply of March 2023 as the template used in the publication of the original article contained errors. The content of the article has remained unaffected.",
          "evidence_type": "text",
          "label": "380 \nM. Afrasiabi  et al. / Procedia CIRP 113 (2022) 378\u2013384\n! \u02d9\u03c1i\n\" \u2248\u03c1i\n#\nj\n\u239b\u239c\u239c",
          "node_id": "egn_evidence_8a33b824308c",
          "page": 3,
          "paper_id": "paper_03",
          "section_id": "paper_03_section_model"
        },
        {
          "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
          "direct_quotation": true,
          "evidence_strength": "moderate",
          "evidence_text": "with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger",
          "evidence_type": "text",
          "label": "with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due ",
          "node_id": "egn_evidence_b5304394449d",
          "page": 3,
          "paper_id": "paper_03",
          "section_id": "paper_03_section_model"
        },
        {
          "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
          "direct_quotation": true,
          "evidence_strength": "strong",
          "evidence_text": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
          "evidence_type": "equation",
          "label": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
          "node_id": "egn_evidence_e80154f01045",
          "page": 3,
          "paper_id": "paper_03",
          "section_id": "paper_03_section_model"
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
          "edge_id": "ege_9a3f982df2bf",
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "HAS_OUTPUT",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_quantity_6529e033d5d5",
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
          "edge_id": "ege_ad963041a653",
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "HAS_INPUT",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_quantity_819f17b4c079",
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
          "edge_id": "ege_d35b149ff5c1",
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "HAS_INPUT",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_quantity_9cf2c08a706f",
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
          "edge_id": "ege_159b1adafc59",
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "HAS_INPUT",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_quantity_b11099900a7c",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_7c7e54132c8a",
          "evidence_ids": [
            "ev_198ff0c9a5fe",
            "ev_456eaaef04cc",
            "ev_67424758c2dd",
            "ev_edf47b8724ed"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "APPLIES_TO_MATERIAL",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_material_2318a070805c",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "condition_bucket": "initial_conditions"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_ead063760db8",
          "evidence_ids": [
            "ev_198ff0c9a5fe"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "REQUIRES_CONDITION",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_condition_0b816f04dce7",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {
            "condition_bucket": "boundary_conditions"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_06e16c1592ae",
          "evidence_ids": [
            "ev_198ff0c9a5fe"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "REQUIRES_CONDITION",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_condition_c5d14786c9fc",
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
          "edge_id": "ege_84f3fab8ea6b",
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "REQUIRES_CONDITION",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_condition_e5e1cdd9096a",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_58282fe6597c",
          "evidence_ids": [
            "ev_198ff0c9a5fe",
            "ev_456eaaef04cc",
            "ev_67424758c2dd",
            "ev_edf47b8724ed"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "HAS_PROCEDURE",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_procedure_5cfcdbfd97f7",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_3f8a8a866f2c",
          "evidence_ids": [
            "ev_198ff0c9a5fe",
            "ev_456eaaef04cc",
            "ev_67424758c2dd",
            "ev_edf47b8724ed"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "VERIFIED_BY",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_verification_df557599118e",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_5dbbe1bdbf88",
          "evidence_ids": [
            "ev_456eaaef04cc"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "DERIVED_FROM",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_evidence_8a33b824308c",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_c2355734cedb",
          "evidence_ids": [
            "ev_198ff0c9a5fe"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "DERIVED_FROM",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_evidence_b5304394449d",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_4a9eb0aba507",
          "evidence_ids": [
            "ev_edf47b8724ed"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "DERIVED_FROM",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_evidence_e80154f01045",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_6f3911afbad0",
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "DERIVED_FROM",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_evidence_ec1edba53067",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_374446d9b6d6",
          "evidence_ids": [
            "ev_198ff0c9a5fe",
            "ev_456eaaef04cc",
            "ev_67424758c2dd",
            "ev_edf47b8724ed"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_eqmodel_69bd221f3ab3",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_section_9e0107f3e021",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_35edf3fe9d36",
          "evidence_ids": [
            "ev_456eaaef04cc"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_evidence_8a33b824308c",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_section_9e0107f3e021",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_bfae93730cb5",
          "evidence_ids": [
            "ev_198ff0c9a5fe"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_evidence_b5304394449d",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_section_9e0107f3e021",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_5f9f60185831",
          "evidence_ids": [
            "ev_edf47b8724ed"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_evidence_e80154f01045",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_section_9e0107f3e021",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_1929f3f77f02",
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_evidence_ec1edba53067",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_section_9e0107f3e021",
          "verification_status": "verified"
        },
        {
          "active": true,
          "attributes": {},
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "edge_id": "ege_153d98a63a36",
          "evidence_ids": [
            "ev_198ff0c9a5fe",
            "ev_456eaaef04cc",
            "ev_67424758c2dd",
            "ev_edf47b8724ed"
          ],
          "introduced_in_version": "engineering_graph_v0001",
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
          "relation": "LOCATED_IN",
          "schema_version": "phase3a5.graph_edge.v1",
          "source_node_id": "egn_section_9e0107f3e021",
          "source_record_ids": [
            "ekr_model_0b5075dd641f"
          ],
          "target_node_id": "egn_paper_4ca8215c37f0",
          "verification_status": "verified"
        }
      ],
      "graph_nodes": [
        {
          "active": true,
          "attributes": {
            "condition_type": "initial_condition",
            "directly_extracted": true,
            "structured_range": null,
            "support_annotation": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_198ff0c9a5fe"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "synthetic initial condition",
          "lifecycle_status": "verified",
          "node_id": "egn_condition_0b816f04dce7",
          "node_type": "Condition",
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
            "condition_type": "boundary_condition",
            "directly_extracted": true,
            "structured_range": null,
            "support_annotation": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_198ff0c9a5fe"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "synthetic boundary condition",
          "lifecycle_status": "verified",
          "node_id": "egn_condition_c5d14786c9fc",
          "node_type": "Condition",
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
            "condition_type": "assumption",
            "directly_extracted": true,
            "structured_range": null,
            "support_annotation": {
              "confidence": null,
              "field_path": "assumptions",
              "label": "direct",
              "rationale": null,
              "supporting_evidence_ids": [
                "ev_67424758c2dd"
              ],
              "warning": null
            }
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "surface particle exposed to evaporation",
          "lifecycle_status": "verified",
          "node_id": "egn_condition_e5e1cdd9096a",
          "node_type": "Condition",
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
            "applicable_regimes": [
              "Source-scoped context involving recoil pressure",
              "Source-scoped context involving keyhole formation"
            ],
            "canonical_equation_key": null,
            "field_support_annotations": [
              {
                "confidence": "moderate",
                "field_path": "purpose",
                "label": "inferred",
                "rationale": "Purpose is inferred from the equation name and packet evidence.",
                "supporting_evidence_ids": [
                  "ev_67424758c2dd",
                  "ev_456eaaef04cc",
                  "ev_198ff0c9a5fe",
                  "ev_edf47b8724ed"
                ],
                "warning": "Inferred Builder field. Non-authoritative until later review."
              },
              {
                "confidence": "moderate",
                "field_path": "implementation_procedure",
                "label": "inferred",
                "rationale": "Implementation steps are derived from the equation text and explicit packet inputs without adding unsupported scientific claims.",
                "supporting_evidence_ids": [
                  "ev_67424758c2dd",
                  "ev_456eaaef04cc",
                  "ev_198ff0c9a5fe",
                  "ev_edf47b8724ed"
                ],
                "warning": "Inferred Builder field. Non-authoritative until later review."
              },
              {
                "confidence": null,
                "field_path": "invalidity_conditions",
                "label": "unknown",
                "rationale": null,
                "supporting_evidence_ids": [
                  "ev_67424758c2dd"
                ],
                "warning": null
              },
              {
                "confidence": "moderate",
                "field_path": "physical_meaning",
                "label": "inferred",
                "rationale": "Physical meaning is inferred cautiously from the explicitly listed phenomena in the packet.",
                "supporting_evidence_ids": [
                  "ev_67424758c2dd",
                  "ev_456eaaef04cc",
                  "ev_198ff0c9a5fe",
                  "ev_edf47b8724ed"
                ],
                "warning": "Inferred Builder field. Non-authoritative until later review."
              },
              {
                "confidence": null,
                "field_path": "assumptions",
                "label": "direct",
                "rationale": null,
                "supporting_evidence_ids": [
                  "ev_67424758c2dd"
                ],
                "warning": null
              },
              {
                "confidence": "moderate",
                "field_path": "applicable_regimes",
                "label": "inferred",
                "rationale": "Applicability is limited to the source-scoped phenomena named in the packet; no broader material or regime range is introduced.",
                "supporting_evidence_ids": [
                  "ev_67424758c2dd",
                  "ev_456eaaef04cc",
                  "ev_198ff0c9a5fe",
                  "ev_edf47b8724ed"
                ],
                "warning": "Inferred Builder field. Non-authoritative until later review."
              }
            ],
            "normalized_equation": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
            "original_equation": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
            "physical_meaning": "Represents the source-scoped behavior associated with recoil pressure, keyhole formation.",
            "purpose": "Computes or represents evaporation recoil force.",
            "record_type": "model"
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
          "label": "Evaporation recoil force",
          "lifecycle_status": "verified",
          "node_id": "egn_eqmodel_69bd221f3ab3",
          "node_type": "EquationModel",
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
            "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
            "direct_quotation": true,
            "evidence_strength": "moderate",
            "evidence_text": "380 \nM. Afrasiabi  et al. / Procedia CIRP 113 (2022) 378\u2013384\n! \u02d9\u03c1i\n\" \u2248\u03c1i\n#\nj\n\u239b\u239c\u239c\u239c\u239c\u239c\u239dvi j + 2\u03b4 h c0\n\u00af\u03c1ij rij\n|ri \u2212r j|2 + \u03b72\n\u239e\u239f\u239f\u239f\u239f\u239f\u23a0\u00b7 \u2207Wij Vj\n(5)\n! \u02d9vi\n\" \u2248\n#\nj\n\u22121\n\u03c1i\n* p j\n\u0393i\n+ pi\n\u0393 j\n+\n\u2207Wij V j +\n(6)\n#\nj\n1\n\u03c1i\n* 2\u00b5i\u00b5j\n\u00b5i + \u00b5 j\n+\n\u03c0ij\u2207Wij Vj + g + 1\n\u03c1i\nbi\n! \u02d9Ti\n\" \u2248\n#\nj\n1\ncp \u03c1i\n* \u00b5i\u00b5j\n\u00b5i + \u00b5 j\n+ mi\n\u03c1 j\n\u03c0ij vji \u00b7 \u2207Wij +\n(7)\n#\nj\n1\ncp \u03c1i\n* 4kik j\nki + k j\n+ mi\n\u03c1j\nTij\nrij\n|ri \u2212r j|2 + \u03b72 \u00b7 \u2207Wij\nin which \u03c0i j = 2(nD + 2) (vij \u00b7 rij) / |r j \u2212ri|2 with nD be-\ning the dimension factor and \u2022ij = \u2022i \u2212\u2022 j for abbreviation,\n\u0393i = ,\nj V jWi j is a renormalization coe\ufb03cient broadly used in\nSPH free surface problems, and \u03b4 = 0.0001 a smoothing param-\neter for the \u03b4\u2013SPH scheme of Antuono et al. [10]. The SPH ker-\nnel W is considered to be a Wendland quintic kernel [23] with\nthe smoothing length h. In Eq. (7), a small parameter \u03b7 = 0.1h\nis inserted in the denominator to prevent the fraction from sin-\ngularity. Please note that an adaptation of Cleary\u2019s multi-phase\nSPH scheme [24] has been used for discretizing the Laplace\noperator in the heat transfer equation.\nSurface tension and thermo-capillary forces play a pivotal\nrole in modeling LPBF processes as they signi\ufb01cantly a\ufb00ect the\ngeometry of the melt pool. See in [25] for the experimental evi-\ndence. In this work, the surface tension model follows the con-\ntinuum surface force (CSF) formulation of Brackbill et al. [26],\ncombined with a tangential term expressing the Marangoni ef-\nfect suggested by Tong and Browne [27]. Previous studies such\nas [18] and [22] have already demonstrated the successful adop-\ntion of this approach in an SPH framework to simulate LPBF\nprocesses.\nThe recoil pressure induced by the evaporation process oc-\ncurring at the surface of a melt pool is the main mechanism\nof keyhole generation during laser during laser-metal process-\ning. Semak and Matsunawa [28] demonstrated this behavior by\nperforming a theoretical analysis. In order to account for this\ncrucial e\ufb00ect within the present simulation framework, an ad-\nditional force per unit mass associated with the recoil pressure,\n\u02c6p, is included in the momentum equation of particle i as:\nFevap\ni\n= \u22121\nmi\n\u02c6pi(T) Ai ni\n(8)\nwherein Ai is the surface area of particle i, ni its surface nor-\nmal, and the temperature-dependent recoil pressure term \u02c6p(T)\nis similar to what [25] and [19] used in LPBF simulations, cal-\nculated from:\n\u02c6pi(T) = 0.54 Pa exp\n-\n\u2212HvMm\nR\n* 1\nT \u22121\nTv\n./\ni\n(9)\nwhere Pa is the ambient pressure, Hv the enthalpy of evapora-\ntion, Mm the molar weight, R the molar gas constant, and Tv the\nboiling temperature. This term acts on the SPH particle located\non the melt pool surface.\n3. Results and discussion\nThe test case studied here pertains to a single-track laser\npowder bed fusion of Inconel\u00ae 718, with the material data from\n[19] (see Tab. 1). A three-dimensional SPH model of this pro-\ncess was built by taking one powder layer of uniformly-spaced\nmaterial grains with a diameter of 30 \u00b5m deposited on a \ufb01xed\n390\u00d7210\u00d750 mm solid substrate. The resulting initial packing\ndensity of the homogeneous powder bed is roughly 52%. Fig. 2\nshows the geometry and initial con\ufb01guration of this problem.\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc65\ud835\udc65\ud835\udc65\ud835\udc65= 390 \u00b5m\n2 \ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc66\ud835\udc66\ud835\udc66\ud835\udc66= 210 \u00b5m\n\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc67\ud835\udc67\ud835\udc67\ud835\udc67= 50 \u00b5m\n2 \ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc5f\ud835\udc3f\ud835\udc3f\ud835\udc3f\ud835\udc3f\nLaser\nFig. 2. Initial con\ufb01guration of the 3D LPBF simulation.\nA total of approx. 76k SPH particles were used to discretize\nthe entire computational domain, leading to medium resolution\nwith a regular particle spacing of 4.38 \u00b5m. As mentioned in\nthe previous section, we consider a Wendland quintic function\nwith a smoothing length of h = 1.2dx for the SPH kernel in all\nsimulations. Due to numerical stability reasons, h has a larger\nmagnitude of 1.8dx for surface and molten particles. Please also\nnote that the validation of the present SPH code has been carried\nout by several analytical and experimental benchmark tests in\nour previous publications [17, 22, 29, 30, 31], hence will not be\nrepeated in this short manuscript.\n3.1. E\ufb00ect of recoil pressure\nAs explained in Sec. 2, the recoil pressure induced by the\nevaporation process has a signi\ufb01cant impact on the melt pool\ndynamics. Two LPBF simulations, i.e., with and without recoil\npressure, were carried out to demonstrate this e\ufb00ect. Both test\ncases consider a laser power of P = 200 W with a scan speed\nof v = 1.5 m/s.\nFig. 3 shows the melt pool shape and vertical velocity com-\nponents of these two cases simulated by the present SPH code.\nAccording to the experimental evidence (e.g., see in [32, 25]),\nthe recoil pressure deforms the liquid surface by pushing the\nliquid sidewards and leads to deeper penetration of the vapor-\nliquid interface. Comparing the predicted melt pool shapes in\nFig. 3 con\ufb01rms this procedure. On the top row, the magnitude\nand distribution of the vertical velocity component illustrate\nhow the material \ufb02ow in the melt pool can vary signi\ufb01cantly\nwhen the recoil pressure is taken into account. Vapor-induced\nvelocities dominate the process dynamics, heavily pushing the\n\ufb02ow downwards at the front of the melt pool. It can also be seen\nthat the inclusion of recoil pressure in this SPH model produces\nThis is a resupply of March 2023 as the template used in the publication of the original article contained errors. The content of the article has remained unaffected.",
            "evidence_type": "text",
            "page": 3,
            "paper_id": "paper_03",
            "section_id": "paper_03_section_model"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_456eaaef04cc"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "380 \nM. Afrasiabi  et al. / Procedia CIRP 113 (2022) 378\u2013384\n! \u02d9\u03c1i\n\" \u2248\u03c1i\n#\nj\n\u239b\u239c\u239c",
          "lifecycle_status": "verified",
          "node_id": "egn_evidence_8a33b824308c",
          "node_type": "Evidence",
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
            "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
            "direct_quotation": true,
            "evidence_strength": "moderate",
            "evidence_text": "with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger",
            "evidence_type": "text",
            "page": 3,
            "paper_id": "paper_03",
            "section_id": "paper_03_section_model"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_198ff0c9a5fe"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due ",
          "lifecycle_status": "verified",
          "node_id": "egn_evidence_b5304394449d",
          "node_type": "Evidence",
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
            "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
            "direct_quotation": true,
            "evidence_strength": "strong",
            "evidence_text": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
            "evidence_type": "equation",
            "page": 3,
            "paper_id": "paper_03",
            "section_id": "paper_03_section_model"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_edf47b8724ed"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
          "lifecycle_status": "verified",
          "node_id": "egn_evidence_e80154f01045",
          "node_type": "Evidence",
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
            "chunk_id": "paper_03_p003_displayed_equation_035e8afa76",
            "direct_quotation": false,
            "evidence_strength": "moderate",
            "evidence_text": "An additional force per unit mass associated with recoil pressure is included in the momentum equation.",
            "evidence_type": "paraphrase",
            "page": 3,
            "paper_id": "paper_03",
            "section_id": "paper_03_section_model"
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "An additional force per unit mass associated with recoil pressure is included in",
          "lifecycle_status": "verified",
          "node_id": "egn_evidence_ec1edba53067",
          "node_type": "Evidence",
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
            "paper_id": "paper_03",
            "source_file": "paper_03_melt_pool_geometry_sph.pdf"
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
          "label": "paper_03",
          "lifecycle_status": "verified",
          "node_id": "egn_paper_4ca8215c37f0",
          "node_type": "Paper",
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
            "steps": [
              {
                "instruction": "Collect the source-scoped inputs and parameters needed to evaluate Evaporation recoil force.",
                "order": 1,
                "produced_outputs": [],
                "required_inputs": [
                  "A_i",
                  "p_hat(T)",
                  "surface particle exposed to evaporation",
                  "with a smoothing length of h = 1.2dx for the SPH kernel in all"
                ],
                "supporting_evidence": [
                  "ev_67424758c2dd",
                  "ev_456eaaef04cc",
                  "ev_198ff0c9a5fe",
                  "ev_edf47b8724ed"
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
                  "Evaporation recoil force"
                ],
                "required_inputs": [
                  "A_i",
                  "p_hat(T)",
                  "surface particle exposed to evaporation",
                  "with a smoothing length of h = 1.2dx for the SPH kernel in all"
                ],
                "supporting_evidence": [
                  "ev_67424758c2dd",
                  "ev_456eaaef04cc",
                  "ev_198ff0c9a5fe",
                  "ev_edf47b8724ed"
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
                "ev_67424758c2dd",
                "ev_456eaaef04cc",
                "ev_198ff0c9a5fe",
                "ev_edf47b8724ed"
              ],
              "warning": "Inferred Builder field. Non-authoritative until later review."
            }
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
          "label": "Evaporation recoil force procedure",
          "lifecycle_status": "verified",
          "node_id": "egn_procedure_5cfcdbfd97f7",
          "node_type": "ImplementationProcedure",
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
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "Evaporation recoil force",
          "lifecycle_status": "verified",
          "node_id": "egn_quantity_6529e033d5d5",
          "node_type": "Quantity",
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
            "description": "particle surface area",
            "role": "variable",
            "support_annotation": null,
            "symbol": "A_i",
            "unit": null,
            "value": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "particle surface area",
          "lifecycle_status": "verified",
          "node_id": "egn_quantity_819f17b4c079",
          "node_type": "Quantity",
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
            "description": "with a smoothing length of h = 1.2dx for the SPH kernel in all",
            "role": "variable",
            "support_annotation": null,
            "symbol": null,
            "unit": null,
            "value": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "with a smoothing length of h = 1.2dx for the SPH kernel in all",
          "lifecycle_status": "verified",
          "node_id": "egn_quantity_9cf2c08a706f",
          "node_type": "Quantity",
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
            "description": "temperature-dependent recoil pressure",
            "role": "variable",
            "support_annotation": null,
            "symbol": "p_hat(T)",
            "unit": null,
            "value": null
          },
          "created_at": "2026-07-23T04:50:19Z",
          "created_by": "phase3a5_engineering_graph_materializer",
          "deprecated_in_version": null,
          "evidence_ids": [
            "ev_67424758c2dd"
          ],
          "introduced_in_version": "engineering_graph_v0001",
          "label": "temperature-dependent recoil pressure",
          "lifecycle_status": "verified",
          "node_id": "egn_quantity_b11099900a7c",
          "node_type": "Quantity",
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
            "page": 3,
            "paper_id": "paper_03",
            "section_id": "paper_03_section_model",
            "section_name": "2. Numerical method"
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
          "label": "2. Numerical method",
          "lifecycle_status": "verified",
          "node_id": "egn_section_9e0107f3e021",
          "node_type": "Section",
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
            "verification_id": "ver_6e21d17cf49a"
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
          "label": "verified",
          "lifecycle_status": "verified",
          "node_id": "egn_verification_df557599118e",
          "node_type": "VerificationResult",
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
        }
      ],
      "implementation_procedure": [
        {
          "instruction": "Collect the source-scoped inputs and parameters needed to evaluate Evaporation recoil force.",
          "order": 1,
          "produced_outputs": [],
          "required_inputs": [
            "A_i",
            "p_hat(T)",
            "surface particle exposed to evaporation",
            "with a smoothing length of h = 1.2dx for the SPH kernel in all"
          ],
          "supporting_evidence": [
            "ev_67424758c2dd",
            "ev_456eaaef04cc",
            "ev_198ff0c9a5fe",
            "ev_edf47b8724ed"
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
            "Evaporation recoil force"
          ],
          "required_inputs": [
            "A_i",
            "p_hat(T)",
            "surface particle exposed to evaporation",
            "with a smoothing length of h = 1.2dx for the SPH kernel in all"
          ],
          "supporting_evidence": [
            "ev_67424758c2dd",
            "ev_456eaaef04cc",
            "ev_198ff0c9a5fe",
            "ev_edf47b8724ed"
          ],
          "unit_notes": [],
          "warnings": [
            "Do not assume unsupported units, calibration constants, or validity ranges."
          ]
        }
      ],
      "initial_conditions": [
        {
          "condition_type": "initial_condition",
          "directly_extracted": true,
          "label": "synthetic initial condition",
          "node_id": "egn_condition_0b816f04dce7",
          "structured_range": null,
          "support_annotation": null
        }
      ],
      "invalidity_conditions": [],
      "missing_information": [
        "Applicability evidence is incomplete for at least one requested constraint."
      ],
      "model_family": "model",
      "numerical_considerations": [
        "Do not assume unsupported units, calibration constants, or validity ranges.",
        "This step is inferred from the source packet and is not yet authoritative."
      ],
      "outputs": [
        {
          "description": null,
          "label": "Evaporation recoil force",
          "node_id": "egn_quantity_6529e033d5d5",
          "role": "output",
          "support_annotation": null,
          "symbol": null,
          "unit": null,
          "value": null
        }
      ],
      "parameters": [],
      "physical_meaning": "Represents the source-scoped behavior associated with recoil pressure, keyhole formation.",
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
      "purpose": "Computes or represents evaporation recoil force.",
      "query_id": "engr_query_d2ac052135cf",
      "required_inputs": [],
      "schema_version": "phase3b1.support_bundle.v1",
      "score_breakdown": {
        "component_scores": {
          "evidence_completeness": 1.0,
          "governance_eligibility": 1.0,
          "implementation_availability": 0.5,
          "input_output_match": 0.5,
          "lexical_relevance": 0.365857,
          "material_applicability_match": 1.0,
          "operating_condition_match": 0.0,
          "provenance_completeness": 1.0,
          "regime_match": 0.5,
          "target_quantity_match": 0.0,
          "verification_quality": 1.0
        },
        "matched_fields": {
          "inputs": [],
          "materials": [
            "synthetic_alloy_a"
          ],
          "regimes": [],
          "target_quantities": []
        },
        "total_score": 0.47744,
        "unmatched_query_constraints": [
          "Applicability evidence is incomplete for at least one requested constraint.",
          "pressure",
          "recoil pressure"
        ]
      },
      "target_quantities": [
        "Evaporation recoil force"
      ],
      "traceability": {
        "edge_traceability": {
          "ege_06e16c1592ae": {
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
          "ege_153d98a63a36": {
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
          "ege_159b1adafc59": {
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
          "ege_1929f3f77f02": {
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
          "ege_35edf3fe9d36": {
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
          "ege_374446d9b6d6": {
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
          "ege_3f8a8a866f2c": {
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
          "ege_4a9eb0aba507": {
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
          "ege_58282fe6597c": {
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
          "ege_5dbbe1bdbf88": {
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
          "ege_5f9f60185831": {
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
          "ege_6f3911afbad0": {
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
          "ege_7c7e54132c8a": {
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
          "ege_84f3fab8ea6b": {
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
          "ege_9a3f982df2bf": {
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
          "ege_ad963041a653": {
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
          "ege_bfae93730cb5": {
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
          "ege_c2355734cedb": {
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
          "ege_d35b149ff5c1": {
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
          "ege_ead063760db8": {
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
          }
        },
        "node_traceability": {
          "egn_condition_0b816f04dce7": {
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
          "egn_condition_c5d14786c9fc": {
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
          "egn_condition_e5e1cdd9096a": {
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
          "egn_eqmodel_69bd221f3ab3": {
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
          "egn_evidence_8a33b824308c": {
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
          "egn_evidence_b5304394449d": {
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
          "egn_evidence_e80154f01045": {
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
          "egn_evidence_ec1edba53067": {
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
          "egn_paper_4ca8215c37f0": {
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
          "egn_procedure_5cfcdbfd97f7": {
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
          "egn_quantity_6529e033d5d5": {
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
          "egn_quantity_819f17b4c079": {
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
          "egn_quantity_9cf2c08a706f": {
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
          "egn_quantity_b11099900a7c": {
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
          "egn_section_9e0107f3e021": {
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
          "egn_verification_df557599118e": {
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
          }
        }
      },
      "units": [],
      "validity_conditions": [],
      "validity_ranges": [],
      "variables": [
        {
          "description": "temperature-dependent recoil pressure",
          "label": "temperature-dependent recoil pressure",
          "node_id": "egn_quantity_b11099900a7c",
          "role": "variable",
          "support_annotation": null,
          "symbol": "p_hat(T)",
          "unit": null,
          "value": null
        },
        {
          "description": "particle surface area",
          "label": "particle surface area",
          "node_id": "egn_quantity_819f17b4c079",
          "role": "variable",
          "support_annotation": null,
          "symbol": "A_i",
          "unit": null,
          "value": null
        },
        {
          "description": "with a smoothing length of h = 1.2dx for the SPH kernel in all",
          "label": "with a smoothing length of h = 1.2dx for the SPH kernel in all",
          "node_id": "egn_quantity_9cf2c08a706f",
          "role": "variable",
          "support_annotation": null,
          "symbol": null,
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
        "node_id": "egn_verification_df557599118e",
        "overall_status": "verified",
        "overall_summary": "Important scientific information remains incomplete; under_review is recommended.",
        "recommended_lifecycle_status": "verified",
        "requested_revisions": [
          "Add numerical stability or singularity notes if relevant.",
          "Document known unsupported regimes or state that they remain unknown."
        ],
        "verification_id": "ver_6e21d17cf49a"
      },
      "warnings": [
        "No compatible structured validity range is documented."
      ]
    },
    {
      "alternatives": [],
      "applicability_judgment": {
        "classification": "insufficient_information",
        "disqualifying_conditions": [],
        "evidence_ids": [
          "egn_evidence_8ac4cfa64132",
          "egn_evidence_c26e3e27fff9",
          "egn_evidence_5ebb44e56f14"
        ],
        "reasons": [
          "Candidate explicitly applies to requested material SYNTHETIC_ALLOY_A."
        ],
        "warnings": [
          "No compatible structured validity range is documented."
        ]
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
      "bundle_id": "engr_bundle_d8aff0ac20eb",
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
      "missing_information": [
        "Applicability evidence is incomplete for at least one requested constraint."
      ],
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
      "query_id": "engr_query_d2ac052135cf",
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
          "input_output_match": 0.5,
          "lexical_relevance": 0.05049,
          "material_applicability_match": 1.0,
          "operating_condition_match": 0.5,
          "provenance_completeness": 0.857143,
          "regime_match": 0.5,
          "target_quantity_match": 0.0,
          "verification_quality": 1.0
        },
        "matched_fields": {
          "inputs": [],
          "materials": [
            "synthetic_alloy_a"
          ],
          "regimes": [],
          "target_quantities": []
        },
        "total_score": 0.41628,
        "unmatched_query_constraints": [
          "Applicability evidence is incomplete for at least one requested constraint.",
          "pressure",
          "recoil pressure"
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
      "warnings": [
        "No compatible structured validity range is documented."
      ]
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
