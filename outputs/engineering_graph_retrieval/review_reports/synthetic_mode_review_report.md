# Engineering Retrieval Review Report: synthetic_mode

## Query: Find a pressure equation for SYNTHETIC_ALLOY_A at 1200 K.
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Gaussian laser heat source (0.414942)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.045712, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 1.0, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Candidate: Evaporation recoil force (0.411522)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.130436, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 1.0, 'regime_match': 0.5, 'operating_condition_match': 0.0, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Gaussian laser heat source', 'legacy': 'Temperature-dependent recoil pressure'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}

## Query: Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius.
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 1
- Candidate: Gaussian laser heat source (0.611654)
- Applicability: applicable
- Score breakdown: {'lexical_relevance': 0.53397, 'target_quantity_match': 0.0, 'input_output_match': 1.0, 'material_applicability_match': 1.0, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 1, 'legacy': 5}, 'top_candidate': {'engineering': 'Gaussian laser heat source', 'legacy': 'Gaussian laser heat source'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 1, 'legacy': 5}}

## Query: What inputs are required to evaluate the Gaussian laser heat source model?
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Gaussian laser heat source (0.441027)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.567445, 'target_quantity_match': 0.0, 'input_output_match': 0.0, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Candidate: Evaporation recoil force (0.292945)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.028374, 'target_quantity_match': 0.0, 'input_output_match': 0.0, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Gaussian laser heat source', 'legacy': 'Gaussian laser heat source'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}

## Query: Is the recoil pressure model applicable to SYNTHETIC_ALLOY_A?
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Evaporation recoil force (0.50744)
- Applicability: applicable
- Score breakdown: {'lexical_relevance': 0.365857, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 1.0, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Candidate: Gaussian laser heat source (0.41248)
- Applicability: applicable
- Score breakdown: {'lexical_relevance': 0.036918, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 1.0, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Evaporation recoil force', 'legacy': 'Temperature-dependent recoil pressure'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}

## Query: Is the recoil pressure model valid at 1800 K for SYNTHETIC_ALLOY_A?
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Evaporation recoil force (0.47744)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.365857, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 1.0, 'regime_match': 0.5, 'operating_condition_match': 0.0, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Candidate: Gaussian laser heat source (0.41628)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.05049, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 1.0, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Evaporation recoil force', 'legacy': 'Temperature-dependent recoil pressure'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}

## Query: Retrieve the implementation procedure for the recoil pressure model.
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Evaporation recoil force (0.454625)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.302231, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 1.0, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Candidate: Gaussian laser heat source (0.367813)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.002393, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 1.0, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Evaporation recoil force', 'legacy': 'Temperature-dependent recoil pressure'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}

## Query: Identify missing inputs for the recoil pressure model.
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Evaporation recoil force (0.370892)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.306756, 'target_quantity_match': 0.0, 'input_output_match': 0.0, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Candidate: Gaussian laser heat source (0.284045)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.006795, 'target_quantity_match': 0.0, 'input_output_match': 0.0, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Evaporation recoil force', 'legacy': 'Temperature-dependent recoil pressure'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}

## Query: Show invalidity conditions for the recoil pressure model.
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Evaporation recoil force (0.432221)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.311505, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Candidate: Gaussian laser heat source (0.345669)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.012593, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Evaporation recoil force', 'legacy': 'Temperature-dependent recoil pressure'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}

## Query: Compare the available pressure and heat source models.
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Gaussian laser heat source (0.433615)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.326686, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Candidate: Evaporation recoil force (0.367035)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.078697, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Gaussian laser heat source', 'legacy': 'laser heat source'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}

## Query: Find a corrosion fatigue crack propagation model for titanium.
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Evaporation recoil force (0.426631)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.005826, 'target_quantity_match': 0.5, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Candidate: Gaussian laser heat source (0.423179)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.003699, 'target_quantity_match': 0.5, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Evaporation recoil force', 'legacy': 'Effective absorptivity model'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}

## Query: Find a heat source model for SYNTHETIC_ALLOY_Z.
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 0
- Legacy comparison: {'eligible_candidate_count': {'engineering': 0, 'legacy': 5}, 'top_candidate': {'engineering': None, 'legacy': 'Point moving heat source model'}, 'implementation_visibility': {'engineering': False, 'legacy': False}, 'governance_visibility': {'engineering': False, 'legacy': False}, 'verification_visibility': {'engineering': False, 'legacy': False}, 'provenance_completeness': {'engineering': 0, 'legacy': 5}}

## Query: Determine whether the recoil pressure model is valid at 3000 K.
- Retrieval mode: ENGINEERING_HYBRID_RULED
- Eligible candidates: 2
- Candidate: Evaporation recoil force (0.400009)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.303604, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.0, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 1.0}
- Candidate: Gaussian laser heat source (0.346622)
- Applicability: insufficient_information
- Score breakdown: {'lexical_relevance': 0.015998, 'target_quantity_match': 0.0, 'input_output_match': 0.5, 'material_applicability_match': 0.5, 'regime_match': 0.5, 'operating_condition_match': 0.5, 'implementation_availability': 0.5, 'evidence_completeness': 1.0, 'verification_quality': 1.0, 'governance_eligibility': 1.0, 'provenance_completeness': 0.857143}
- Legacy comparison: {'eligible_candidate_count': {'engineering': 2, 'legacy': 5}, 'top_candidate': {'engineering': 'Evaporation recoil force', 'legacy': 'Temperature-dependent recoil pressure'}, 'implementation_visibility': {'engineering': True, 'legacy': False}, 'governance_visibility': {'engineering': True, 'legacy': False}, 'verification_visibility': {'engineering': True, 'legacy': False}, 'provenance_completeness': {'engineering': 2, 'legacy': 5}}
