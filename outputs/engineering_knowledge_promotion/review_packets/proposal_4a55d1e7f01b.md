# Review Packet: Temperature-dependent recoil pressure

## 1. Record identity
- Proposal ID: `proposal_4a55d1e7f01b`
- Record ID: `ekr_eq_d7bc51d39e69`
- Name: Temperature-dependent recoil pressure

## 2. Source paper and provenance
- Paper: `paper_03`
- Page: `3`
- Section: `2. Numerical method`
- Chunk: `paper_03_p003_displayed_equation_2b62e107e5`

## 3. Equation/model
\hat{p}(T)=0.54P_a\exp[-H_vM_m/R(1/T-1/T_v)]

## 4. What it represents
Represents the source-scoped behavior associated with metal evaporation, recoil pressure.

## 5. Why it matters
Computes or represents temperature-dependent recoil pressure.

## 6. Inputs and outputs
- surface temperature
- boiling temperature
- The SPH kernel W is considered to be a Wendland quintic kernel [23] with
- Temperature-dependent recoil pressure

## 7. Variable and parameter definitions
- T: surface temperature
- T_v: boiling temperature
- The SPH kernel W is considered to be a Wendland quintic kernel [23] with: The SPH kernel W is considered to be a Wendland quintic kernel [23] with

## 8. Assumptions

## 9. Applicability
- Regime: Source-scoped context involving metal evaporation
- Regime: Source-scoped context involving recoil pressure

## 10. Validity and invalidity

## 11. Implementation guidance
- Step 1: Collect the source-scoped inputs and parameters needed to evaluate Temperature-dependent recoil pressure.
- Step 2: Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.

## 12. Evidence excerpts
- paper_03 p.3: The recoil pressure term is an exponential function of temperature and acts on melt-pool surface particles.
- paper_03 p.3: 380 
M. Afrasiabi  et al. / Procedia CIRP 113 (2022) 378–384
! ˙ρi
" ≈ρi
#
j
⎛⎜⎜⎜⎜⎜⎝vi j + 2δ h c0
¯ρij rij
|ri −r j|2 + η2
⎞⎟⎟⎟⎟⎟⎠· ∇Wij Vj
(5)
! ˙vi
" ≈
#
j
−1
ρi
* p j
Γi
+ pi
Γ j
+
∇Wij V j +
(6)
#
j
1
ρi
* 2µiµj
µi + µ j
+
πij∇Wij Vj + g + 1
ρi
bi
! ˙Ti
" ≈
#
j
1
cp ρi
* µiµj
µi + µ j
+ mi
ρ j
πij vji · ∇Wij +
(7)
#
j
1
cp ρi
* 4kik j
ki + k j
+ mi
ρj
Tij
rij
|ri −r j|2 + η2 · ∇Wij
in which πi j = 2(nD + 2) (vij · rij) / |r j −ri|2 with nD be-
ing the dimension factor and •ij = •i −• j for abbreviation,
Γi = ,
j V jWi j is a renormalization coeﬃcient broadly used in
SPH free surface problems, and δ = 0.0001 a smoothing param-
eter for the δ–SPH scheme of Antuono et al. [10]. The SPH ker-
nel W is considered to be a Wendland quintic kernel [23] with
the smoothing length h. In Eq. (7), a small parameter η = 0.1h
is inserted in the denominator to prevent the fraction from sin-
gularity. Please note that an adaptation of Cleary’s multi-phase
SPH scheme [24] has been used for discretizing the Laplace
operator in the heat transfer equation.
Surface tension and thermo-capillary forces play a pivotal
role in modeling LPBF processes as they signiﬁcantly aﬀect the
geometry of the melt pool. See in [25] for the experimental evi-
dence. In this work, the surface tension model follows the con-
tinuum surface force (CSF) formulation of Brackbill et al. [26],
combined with a tangential term expressing the Marangoni ef-
fect suggested by Tong and Browne [27]. Previous studies such
as [18] and [22] have already demonstrated the successful adop-
tion of this approach in an SPH framework to simulate LPBF
processes.
The recoil pressure induced by the evaporation process oc-
curring at the surface of a melt pool is the main mechanism
of keyhole generation during laser during laser-metal process-
ing. Semak and Matsunawa [28] demonstrated this behavior by
performing a theoretical analysis. In order to account for this
crucial eﬀect within the present simulation framework, an ad-
ditional force per unit mass associated with the recoil pressure,
ˆp, is included in the momentum equation of particle i as:
Fevap
i
= −1
mi
ˆpi(T) Ai ni
(8)
wherein Ai is the surface area of particle i, ni its surface nor-
mal, and the temperature-dependent recoil pressure term ˆp(T)
is similar to what [25] and [19] used in LPBF simulations, cal-
culated from:
ˆpi(T) = 0.54 Pa exp
-
−HvMm
R
* 1
T −1
Tv
./
i
(9)
where Pa is the ambient pressure, Hv the enthalpy of evapora-
tion, Mm the molar weight, R the molar gas constant, and Tv the
boiling temperature. This term acts on the SPH particle located
on the melt pool surface.
3. Results and discussion
The test case studied here pertains to a single-track laser
powder bed fusion of Inconel® 718, with the material data from
[19] (see Tab. 1). A three-dimensional SPH model of this pro-
cess was built by taking one powder layer of uniformly-spaced
material grains with a diameter of 30 µm deposited on a ﬁxed
390×210×50 mm solid substrate. The resulting initial packing
density of the homogeneous powder bed is roughly 52%. Fig. 2
shows the geometry and initial conﬁguration of this problem.
𝐿𝐿𝐿𝐿𝑥𝑥𝑥𝑥= 390 µm
2 𝑟𝑟𝑟𝑟𝐿𝐿𝐿𝐿
𝐿𝐿𝐿𝐿𝑦𝑦𝑦𝑦= 210 µm
𝐿𝐿𝐿𝐿𝑧𝑧𝑧𝑧= 50 µm
2 𝑟𝑟𝑟𝑟𝐿𝐿𝐿𝐿
Laser
Fig. 2. Initial conﬁguration of the 3D LPBF simulation.
A total of approx. 76k SPH particles were used to discretize
the entire computational domain, leading to medium resolution
with a regular particle spacing of 4.38 µm. As mentioned in
the previous section, we consider a Wendland quintic function
with a smoothing length of h = 1.2dx for the SPH kernel in all
simulations. Due to numerical stability reasons, h has a larger
magnitude of 1.8dx for surface and molten particles. Please also
note that the validation of the present SPH code has been carried
out by several analytical and experimental benchmark tests in
our previous publications [17, 22, 29, 30, 31], hence will not be
repeated in this short manuscript.
3.1. Eﬀect of recoil pressure
As explained in Sec. 2, the recoil pressure induced by the
evaporation process has a signiﬁcant impact on the melt pool
dynamics. Two LPBF simulations, i.e., with and without recoil
pressure, were carried out to demonstrate this eﬀect. Both test
cases consider a laser power of P = 200 W with a scan speed
of v = 1.5 m/s.
Fig. 3 shows the melt pool shape and vertical velocity com-
ponents of these two cases simulated by the present SPH code.
According to the experimental evidence (e.g., see in [32, 25]),
the recoil pressure deforms the liquid surface by pushing the
liquid sidewards and leads to deeper penetration of the vapor-
liquid interface. Comparing the predicted melt pool shapes in
Fig. 3 conﬁrms this procedure. On the top row, the magnitude
and distribution of the vertical velocity component illustrate
how the material ﬂow in the melt pool can vary signiﬁcantly
when the recoil pressure is taken into account. Vapor-induced
velocities dominate the process dynamics, heavily pushing the
ﬂow downwards at the front of the melt pool. It can also be seen
that the inclusion of recoil pressure in this SPH model produces
This is a resupply of March 2023 as the template used in the publication of the original article contained errors. The content of the article has remained unaffected.
- paper_03 p.3: SPH free surface problems, and δ = 0.0001 a smoothing parameter for the δ-SPH scheme of Antuono et al. [10]. The SPH kernel W is considered to be a Wendland quintic kernel [23] with
- paper_03 p.3: \hat{p}(T)=0.54P_a\exp[-H_vM_m/R(1/T-1/T_v)]

## 13. Builder annotations
- purpose: inferred
- implementation_procedure: inferred
- invalidity_conditions: unknown
- physical_meaning: inferred
- assumptions: unknown
- applicable_regimes: inferred

## 14. Verifier findings by category
- TRANSCRIPTION: supported - Original equation text is present and directly anchored to equation evidence.
- VARIABLE_DEFINITION: supported_with_limitations - Structured variables are present, but semantic definitions still depend on source interpretation.
- UNIT: insufficient_information - No explicit unit text is available in the Builder record.
- DIMENSIONAL: not_checked - Dimensional consistency was not checked because explicit units are largely absent.
- ASSUMPTION: insufficient_information - No assumptions information is documented in the Builder record.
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
- ASSUMPTION: No assumptions information is documented in the Builder record.
- INITIAL_CONDITION: No initial conditions information is documented in the Builder record.
- BOUNDARY_CONDITION: No boundary conditions information is documented in the Builder record.
- MATERIAL_APPLICABILITY: No material applicability claim is documented by the Builder.

## 16. Blocking gaps
- MISSING_VARIABLE_DEFINITION: Structured variables are present, but semantic definitions still depend on source interpretation.
- INSUFFICIENT_EVIDENCE: Major reviewed claims are traceable to evidence, but completeness remains limited.

## 17. Non-blocking limitations
- MISSING_UNITS: No explicit unit text is available in the Builder record.
- DIMENSIONAL_UNCERTAINTY: Dimensional consistency was not checked because explicit units are largely absent.
- OTHER: No assumptions information is documented in the Builder record.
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
- Readiness score: 0
- Recommended action: HOLD_FOR_MORE_EVIDENCE

## 19. Human-review checklist
- Confirm the equation/model identity is preserved exactly.
- Confirm no unsupported scientific enrichment has been added.
- Confirm limitations are acceptable for user-facing governed retrieval.
- Confirm evidence and provenance support every accepted claim.

## 20. Exact consequences of acceptance
- The record becomes eligible for governed retrieval only if explicitly approved.
- Any approved limitations and warnings must propagate to retrieval, answer generation, and Streamlit display.