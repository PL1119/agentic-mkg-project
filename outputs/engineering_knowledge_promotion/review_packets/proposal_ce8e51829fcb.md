# Review Packet: Point moving heat source model

## 1. Record identity
- Proposal ID: `proposal_ce8e51829fcb`
- Record ID: `ekr_model_27b8e1ad77f2`
- Name: Point moving heat source model

## 2. Source paper and provenance
- Paper: `paper_02`
- Page: `4`
- Section: `2. Analytical Modeling`
- Chunk: `None`

## 3. Equation/model
\theta(x,y,z)=\frac{PA_e}{2\pi kR(T_m-T_0)}\exp[-u(R+x)/(2\alpha)]

## 4. What it represents
Represents the source-scoped behavior associated with thermal conduction, melt pool formation.

## 5. Why it matters
Computes or represents point moving heat source model.

## 6. Inputs and outputs
- dimensionless temperature
- distance from heat source
- Point moving heat source model

## 7. Variable and parameter definitions
- theta: dimensionless temperature
- R: distance from heat source

## 8. Assumptions
- semi-infinite medium
- temperature-independent material properties
- boundary heat loss neglected

## 9. Applicability
- Regime: Source-scoped context involving thermal conduction
- Regime: Source-scoped context involving melt pool formation

## 10. Validity and invalidity

## 11. Implementation guidance
- Step 1: Collect the source-scoped inputs and parameters needed to evaluate Point moving heat source model.
- Step 2: Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.

## 12. Evidence excerpts
- paper_02 p.4: The model is based on a semi-infinite medium, thermal conduction, and temperature-independent properties; boundary heat loss is not considered.
- paper_02 p.4: Appl. Sci. 2022, 12, 11926
4 of 10
r, c Tm are the material properties, density, speciﬁc heat capacity and melting temperature,
respectively. L⇤
th =
#p
Da/u
$
/a represents the normalized thermal diffusion length [20].
The analytical thermal model to calculate the temperature distribution is a point
moving heat source model, which was derived by Carslaw et al. in [41] based on the
assumptions of semi-inﬁnite medium, thermal conduction, and temperature-independent
material properties. It should be noted that there will be heat loss at part boundaries in
LPBF through thermal conduction, convection, and radiation [42]. In this thermal model,
the boundary heat loss is not considered. The thermal model can be expressed as:
qlaser(x, y, z) =
PA
2pkR(Tm −T0)exp
✓−u(R + x)
2k
◆
(2)
In this equation, qlaser =
T−T0
Tm−T0 is the dimensionless temperature, T0 and Tm denote the
melting temperature and initial temperature (room temperature or preheating temperature),
respectively. P and u represent the laser power and moving speed. A represents the laser
absorptivity of the material. k = k
rc is the thermal diffusivity obtained from thermal conduc-
tivity k, density r and heat capacity c. R =
p
x2 + y2 + z2 is the distance of the calculated
point from the heat source, (x, y, z) represent the coordinate in the calculation domain.
3. Experimental Validation and Discussion
In this research, an analytical modeling strategy was developed for the molten pool
geometries prediction in LPBF. The process conditions-dependent laser absorptivity was
calculated by an empirical model. The molten pool shapes were determined by comparing
melting temperature with the temperature ﬁeld predicted by a closed-form point moving
heat source model. Ti6Al4V was employed as the material to validate the prediction
accuracy of the presented analytical method. The experimental measurements of the
molten pool size of Ti6Al4V in single-track experiments were used for validation, and were
reported in [22]. The process conditions and experimental data of molten pool size are
shown in Table 1. It should be noted that the molten pool dimensions were measured
through image analysis of the optical micrographs of the molten pool cross-sections.
Table 1. Comparison between experimental [22] and predicted molten pool size of Ti6Al4V.
Case
Number
Power
(W)
Scanning
Speed
(mm/s)
Normalized
Enthalpy
Calculated
Absorptivity
Measured Results
Predicted Results
Depth
(µm)
Width
(µm)
Depth
(µm)
Width
(µm)
Length
(µm)
1
100
500
4.6
0.57
43.6
117.9
54.5
105.5
180.9
2
100
750
3.7
0.48
31.9
98.0
42.4
85.4
145.7
3
150
500
6.9
0.65
100.9
145.0
72.7
145.7
291.5
4
150
750
5.6
0.57
72.0
134.4
58.6
115.6
251.3
5
150
1000
4.9
0.51
52.7
115.3
46.5
95.5
216.1
6
150
1200
4.4
0.46
49.2
108.1
42.4
85.4
201.0
7
195
500
8.9
0.68
174.9
192.8
86.9
175.9
386.9
8
195
750
7.3
0.62
110.5
160.6
68.7
135.7
351.8
9
195
1000
6.3
0.57
81.1
129.7
58.6
115.6
316.6
10
195
1200
5.8
0.53
63.9
122.5
50.5
95.5
286.4
To calculate the absorptivity under different process conditions, the material properties
of Ti6Al4V are needed as inputs, which are shown in Table 2. These material properties
are assumed to be temperature-independent, which are chosen as the values at melting
temperature (Tm) of Ti6Al4V. The minimal absorptivity (Am) of Ti6Al4V in the transition
regime from conduction mode to keyhole mode was measured as 0.45 [43]. The laser beam
radius is 50 µm [22]. The calculated absorptivity under various process conditions is also
shown in Table 1. It should be noted that the initial temperature for the LPBF process in
- paper_02 p.4: \theta(x,y,z)=\frac{PA_e}{2\pi kR(T_m-T_0)}\exp[-u(R+x)/(2\alpha)]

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
- NUMERICAL: insufficient_information - The equation contains division-like structure, but no numerical caveats are documented.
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
- OTHER: The equation contains division-like structure, but no numerical caveats are documented.
- INFERRED_FIELD_TOO_STRONG: Inferred claims are explicitly labeled and justified, but still require cautious downstream use.
- MISSING_IMPLEMENTATION_DETAIL: Add numerical stability or singularity notes if relevant.
- MISSING_INVALIDITY_INFORMATION: Document known unsupported regimes or state that they remain unknown.

## 18. Promotion readiness
- Readiness class: MORE_EVIDENCE_REQUIRED
- Readiness score: 8
- Recommended action: HOLD_FOR_MORE_EVIDENCE

## 19. Human-review checklist
- Confirm the equation/model identity is preserved exactly.
- Confirm no unsupported scientific enrichment has been added.
- Confirm limitations are acceptable for user-facing governed retrieval.
- Confirm evidence and provenance support every accepted claim.

## 20. Exact consequences of acceptance
- The record becomes eligible for governed retrieval only if explicitly approved.
- Any approved limitations and warnings must propagate to retrieval, answer generation, and Streamlit display.