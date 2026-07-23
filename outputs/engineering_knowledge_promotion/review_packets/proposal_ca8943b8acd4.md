# Review Packet: Distance-based confidence

## 1. Record identity
- Proposal ID: `proposal_ca8943b8acd4`
- Record ID: `ekr_eq_46280fde433f`
- Name: Distance-based confidence

## 2. Source paper and provenance
- Paper: `paper_01`
- Page: `20`
- Section: `2.7 Confidence scoring framework`
- Chunk: `None`

## 3. Equation/model
S_{dist}=\exp(-\alpha_d d_{norm})

## 4. What it represents
Represents the source-scoped behavior associated with extrapolation confidence decay.

## 5. Why it matters
Computes or represents distance-based confidence.

## 6. Inputs and outputs
- normalized extrapolation distance
- confidence decay-rate parameter
- Distance-based confidence

## 7. Variable and parameter definitions
- d_norm: normalized extrapolation distance
- alpha_d: confidence decay-rate parameter

## 8. Assumptions
- training bounds define extrapolation distance

## 9. Applicability
- Regime: Source-scoped context involving extrapolation confidence decay

## 10. Validity and invalidity

## 11. Implementation guidance
- Step 1: Collect the source-scoped inputs and parameters needed to evaluate Distance-based confidence.
- Step 2: Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.

## 12. Evidence excerpts
- paper_01 p.20: The normalized extrapolation distance was mapped to a confidence score using Sdist = exp(-alpha_d dnorm).
- paper_01 p.20: - 20 -
the training domain, and the consistency with domain knowledge encoded in the graph. 
Confidence analysis is performed on experimentally acquired data, extrapolation evaluation 
points, and analytically fitted models that are calibrated using nonlinear least-squares 
optimization (Vugrin et al., 2007). The final confidence score integrates extrapolation distance, 
statistical evidence, and physics-based consistency into a quantitative indicator. 
2.7.1 Extrapolation distance and distance-based confidence 
Extrapolation distance quantifies the extent to which an evaluation point lies outside the 
training domain (Chen, 2015). For variable 𝑥 with training [𝑥𝑚𝑖𝑛, 𝑥𝑚𝑎𝑥] , the extrapolation 
distance is defined as follows: 
 
𝑑(𝑥) = {
𝑥− 𝑥𝑚𝑎𝑥 ,
𝑥𝑚𝑖𝑛−𝑥 ,
0
𝑥> 𝑥𝑚𝑎𝑥
𝑥< 𝑥𝑚𝑖𝑛
𝑜𝑡ℎ𝑒𝑟𝑤𝑖𝑠𝑒.
 
(9) 
 
For multivariate extrapolation, the extrapolation distances computed for the individual 
variables were normalized by their respective training ranges and combined using a Euclidean 
formulation to obtain a single normalized extrapolation distance. 
 
𝑑𝑛𝑜𝑟𝑚= √∑(
𝑑(𝑥𝑖)
𝑥𝑚𝑎𝑥,𝑖− 𝑥𝑚𝑖𝑛,𝑖
)
2
𝑖
 
(10) 
 
The normalized extrapolation distance was then mapped to a confidence score using an 
exponential decay function. 
 
𝑆𝑑𝑖𝑠𝑡= exp (−𝛼𝑑 ∙ 𝑑𝑛𝑜𝑟𝑚) 
(11) 
 
where 𝛼𝑑 is a parameter that controls the rate at which confidence decreases as the 
extrapolation distance increases. This formulation ensures that predictions within the training 
domain incur no penalty, whereas confidence decreases smoothly and monotonically in the 
extrapolation regions.
- paper_01 p.20: S_{dist}=\exp(-\alpha_d d_{norm})

## 13. Builder annotations
- purpose: inferred
- implementation_procedure: inferred
- invalidity_conditions: unknown
- physical_meaning: inferred
- assumptions: direct
- applicable_regimes: inferred

## 14. Verifier findings by category
- TRANSCRIPTION: supported - Original equation text is present and directly anchored to equation evidence.
- VARIABLE_DEFINITION: supported_with_limitations - Structured variables are present, but semantic definitions still depend on source interpretation.
- UNIT: insufficient_information - No explicit unit text is available in the Builder record.
- DIMENSIONAL: not_checked - Dimensional consistency was not checked because explicit units are largely absent.
- ASSUMPTION: supported - Assumptions entries are present with evidence references.
- INITIAL_CONDITION: insufficient_information - No initial conditions information is documented in the Builder record.
- BOUNDARY_CONDITION: insufficient_information - No boundary conditions information is documented in the Builder record.
- MATERIAL_APPLICABILITY: insufficient_information - No material applicability claim is documented by the Builder.
- REGIME_APPLICABILITY: supported_with_limitations - Regime applicability claim is traceable to packet evidence.
- VALIDITY_RANGE: insufficient_information - No explicit validity range is documented by the Builder.
- INVALIDITY: insufficient_information - The Builder record does not identify unsupported regimes or invalidity conditions.
- IMPLEMENTATION: supported_with_limitations - Implementation guidance is structured and ordered, but remains non-authoritative and partly inferred.
- NUMERICAL: insufficient_information - No explicit numerical concerns or calibration requirements are documented.
- EVIDENCE: supported_with_limitations - Major reviewed claims are traceable to evidence, but completeness remains limited.
- INFERENCE: supported_with_limitations - Inferred claims are explicitly labeled and justified, but still require cautious downstream use.

## 15. Controller decision and rationale
- Action: HOLD_FOR_MORE_EVIDENCE
- Summary: Hold the proposal for more evidence before any graph action is considered.
- Verifier left important scientific questions unresolved, so the proposal should wait for stronger evidence.
- UNIT: No explicit unit text is available in the Builder record.
- INITIAL_CONDITION: No initial conditions information is documented in the Builder record.
- BOUNDARY_CONDITION: No boundary conditions information is documented in the Builder record.
- MATERIAL_APPLICABILITY: No material applicability claim is documented by the Builder.
- VALIDITY_RANGE: No explicit validity range is documented by the Builder.

## 16. Blocking gaps
- MISSING_VARIABLE_DEFINITION: Structured variables are present, but semantic definitions still depend on source interpretation.
- INSUFFICIENT_EVIDENCE: Major reviewed claims are traceable to evidence, but completeness remains limited.

## 17. Non-blocking limitations
- MISSING_UNITS: No explicit unit text is available in the Builder record.
- DIMENSIONAL_UNCERTAINTY: Dimensional consistency was not checked because explicit units are largely absent.
- OTHER: No initial conditions information is documented in the Builder record.
- OTHER: No boundary conditions information is documented in the Builder record.
- MISSING_APPLICABILITY_EVIDENCE: No material applicability claim is documented by the Builder.
- OTHER: Regime applicability claim is traceable to packet evidence.
- MISSING_VALIDITY_RANGE: No explicit validity range is documented by the Builder.
- MISSING_INVALIDITY_INFORMATION: The Builder record does not identify unsupported regimes or invalidity conditions.
- MISSING_IMPLEMENTATION_DETAIL: Implementation guidance is structured and ordered, but remains non-authoritative and partly inferred.
- OTHER: No explicit numerical concerns or calibration requirements are documented.
- INFERRED_FIELD_TOO_STRONG: Inferred claims are explicitly labeled and justified, but still require cautious downstream use.
- MISSING_INVALIDITY_INFORMATION: Document known unsupported regimes or state that they remain unknown.

## 18. Promotion readiness
- Readiness class: MORE_EVIDENCE_REQUIRED
- Readiness score: 12
- Recommended action: HOLD_FOR_MORE_EVIDENCE

## 19. Human-review checklist
- Confirm the equation/model identity is preserved exactly.
- Confirm no unsupported scientific enrichment has been added.
- Confirm limitations are acceptable for user-facing governed retrieval.
- Confirm evidence and provenance support every accepted claim.

## 20. Exact consequences of acceptance
- The record becomes eligible for governed retrieval only if explicitly approved.
- Any approved limitations and warnings must propagate to retrieval, answer generation, and Streamlit display.