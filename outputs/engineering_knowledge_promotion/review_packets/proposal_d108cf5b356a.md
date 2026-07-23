# Review Packet: Equation-centered cluster

## 1. Record identity
- Proposal ID: `proposal_d108cf5b356a`
- Record ID: `ekr_model_f343c96b4ffa`
- Name: Equation-centered cluster

## 2. Source paper and provenance
- Paper: `paper_01`
- Page: `14`
- Section: `2.4 Hierarchical MKG construction`
- Chunk: `paper_01_p014_displayed_equation_c83ebffa90`

## 3. Equation/model
C_q = {q} \cup N(q)

## 4. What it represents
Not explicitly stated.

## 5. Why it matters
Computes or represents equation-centered cluster.

## 6. Inputs and outputs
- equation node
- adjacent variables and assumptions
- Equation-centered cluster

## 7. Variable and parameter definitions
- q: equation node
- N(q): adjacent variables and assumptions

## 8. Assumptions
- cluster has at least three members

## 9. Applicability

## 10. Validity and invalidity

## 11. Implementation guidance
- Step 1: Collect the source-scoped inputs and parameters needed to evaluate Equation-centered cluster.
- Step 2: Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.

## 12. Evidence excerpts
- paper_01 p.14: An equation-centered cluster is defined as Cq={q} union N(q), and created whenever |Cq| >= 3.
- paper_01 p.14: - 14 -
while using embedding-based similarity to complement sparsely connected regions. Appendix 
C provides the formal definitions.  
All original entities and relations are preserved in Layer 0 (L0), ensuring that fine-grained 
knowledge remains accessible for downstream reasoning and drill-down retrieval. The higher 
layers retain explicit mapping to L0 to guarantee interpretability. 
In Layer 1, ontology-type constraints are applied to form equation-centric clusters representing 
the local physical modeling units. For each equation, the adjacent variables and assumptions 
are identified as follows: 
 
𝑁(𝑞) = {𝑣 | (𝑞, 𝑣) ∈ 𝐸𝑅, 𝑣∈ 𝑉𝑣𝑎𝑟 ∪ 𝑉𝑎𝑠𝑠𝑢𝑚𝑝} 
(3) 
 
An equation-centered cluster is then defined as: 
 
𝐶𝑞= {𝑞} ∪  𝑁(𝑞),  
(4) 
 
and created whenever |𝐶𝑞| ≥3. This constraint ensures that the equations remain grouped 
with their modeling components rather than dispersed across heterogeneous 
communities. 
Entities not assigned to equation-centric clusters were grouped by applying the Louvain 
algorithm to the hybrid graph (Blondel et al., 2008). For higher layers (layers 2 and above), 
clusters from the previous layer were treated as units for another round of Louvain clustering. 
For each cluster 𝐶𝑘, we computed the centroid embedding as 
 
𝑐𝑘=
1
|𝐶𝑘| ∑𝑒𝑖
𝑖∈𝐶𝑘
, 
(5) 
 
and generated a one-sentence semantic summary𝑠𝑘 using GPT-4o mini(OpenAI, 2024). The 
new embedding for the next layer is constructed as 
 
𝑒𝑘
(𝑙+1) = [
0384
𝑇𝑒𝑥𝑡𝐸𝑚𝑏𝑒𝑑(𝑠𝑘)], 
(6) 
 
yielding a 1,920-dimensional hybrid representation.
- paper_01 p.14: are identified as follows: 𝑁(𝑞) = {𝑣 | (𝑞, 𝑣) ∈ 𝐸𝑅, 𝑣∈ 𝑉𝑣𝑎𝑟 ∪ 𝑉𝑎𝑠𝑠𝑢𝑚𝑝}
- paper_01 p.14: C_q = {q} \cup N(q)

## 13. Builder annotations
- purpose: inferred
- implementation_procedure: inferred
- invalidity_conditions: unknown
- physical_meaning: unknown
- assumptions: direct
- applicable_regimes: unknown

## 14. Verifier findings by category
- TRANSCRIPTION: supported - Original equation text is present and directly anchored to equation evidence.
- VARIABLE_DEFINITION: supported_with_limitations - Structured variables are present, but semantic definitions still depend on source interpretation.
- UNIT: insufficient_information - No explicit unit text is available in the Builder record.
- DIMENSIONAL: not_checked - Dimensional consistency was not checked because explicit units are largely absent.
- ASSUMPTION: supported - Assumptions entries are present with evidence references.
- INITIAL_CONDITION: insufficient_information - No initial conditions information is documented in the Builder record.
- BOUNDARY_CONDITION: insufficient_information - No boundary conditions information is documented in the Builder record.
- MATERIAL_APPLICABILITY: insufficient_information - No material applicability claim is documented by the Builder.
- REGIME_APPLICABILITY: insufficient_information - No explicit regime applicability claim is documented by the Builder.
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
- REGIME_APPLICABILITY: No explicit regime applicability claim is documented by the Builder.

## 16. Blocking gaps
- MISSING_VARIABLE_DEFINITION: Structured variables are present, but semantic definitions still depend on source interpretation.
- INSUFFICIENT_EVIDENCE: Major reviewed claims are traceable to evidence, but completeness remains limited.

## 17. Non-blocking limitations
- MISSING_UNITS: No explicit unit text is available in the Builder record.
- DIMENSIONAL_UNCERTAINTY: Dimensional consistency was not checked because explicit units are largely absent.
- OTHER: No initial conditions information is documented in the Builder record.
- OTHER: No boundary conditions information is documented in the Builder record.
- MISSING_APPLICABILITY_EVIDENCE: No material applicability claim is documented by the Builder.
- OTHER: No explicit regime applicability claim is documented by the Builder.
- MISSING_VALIDITY_RANGE: No explicit validity range is documented by the Builder.
- MISSING_INVALIDITY_INFORMATION: The Builder record does not identify unsupported regimes or invalidity conditions.
- MISSING_IMPLEMENTATION_DETAIL: Implementation guidance is structured and ordered, but remains non-authoritative and partly inferred.
- OTHER: No explicit numerical concerns or calibration requirements are documented.
- INFERRED_FIELD_TOO_STRONG: Inferred claims are explicitly labeled and justified, but still require cautious downstream use.
- MISSING_INVALIDITY_INFORMATION: Document known unsupported regimes or state that they remain unknown.

## 18. Promotion readiness
- Readiness class: MORE_EVIDENCE_REQUIRED
- Readiness score: 7
- Recommended action: HOLD_FOR_MORE_EVIDENCE

## 19. Human-review checklist
- Confirm the equation/model identity is preserved exactly.
- Confirm no unsupported scientific enrichment has been added.
- Confirm limitations are acceptable for user-facing governed retrieval.
- Confirm evidence and provenance support every accepted claim.

## 20. Exact consequences of acceptance
- The record becomes eligible for governed retrieval only if explicitly approved.
- Any approved limitations and warnings must propagate to retrieval, answer generation, and Streamlit display.