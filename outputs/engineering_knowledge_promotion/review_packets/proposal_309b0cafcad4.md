# Review Packet: Porosity response surface

## 1. Record identity
- Proposal ID: `proposal_309b0cafcad4`
- Record ID: `ekr_model_e9d8ea42bf35`
- Name: Porosity response surface

## 2. Source paper and provenance
- Paper: `paper_05`
- Page: `3`
- Section: `2.1 Process parameter optimization`
- Chunk: `None`

## 3. Equation/model
P=aX_1+bX_2+cX_3+dX_1^2+eX_2^2+fX_3^2+gX_1X_2+hX_1X_3+iX_2X_3+j

## 4. What it represents
Represents the source-scoped behavior associated with LPBF densification.

## 5. Why it matters
Computes or represents porosity response surface.

## 6. Inputs and outputs
- coded scanning speed
- coded laser power
- coded hatch distance
- Porosity response surface

## 7. Variable and parameter definitions
- X1: coded scanning speed
- X2: coded laser power
- X3: coded hatch distance

## 8. Assumptions
- second-order polynomial response surface
- ordinary least-squares fit

## 9. Applicability
- Regime: Source-scoped context involving LPBF densification

## 10. Validity and invalidity

## 11. Implementation guidance
- Step 1: Collect the source-scoped inputs and parameters needed to evaluate Porosity response surface.
- Step 2: Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.

## 12. Evidence excerpts
- paper_05 p.3: A second-order polynomial function was used to describe the influence of three process parameters on porosity.
- paper_05 p.3: Bermingham et al. (2015), Mantri et al. (2017), Xue et al. (2019),
Zhang et al. (2019), Zhang et al. (2020b), Wang et al. (2021), and
Kennedy et al. (2022). Additionally, the possibility of Y2O3 particles
acting as the nuclei for β-grain formation in titanium is discussed
(Tian et al., 2006; Xu et al., 2020; Wang et al., 2021; Kennedy et al.,
2022), among other possible inﬂuences of yttrium or Y2O3, which
will be addressed later. Within the present study, the combined
effects of the described alloying elements are investigated in order to
develop a (more) biocompatible near-α or (α+β) titanium alloy
tailored to LPBF printing. The effects of yttrium and boron additions
on biocompatibility or potential toxicity were investigated by
Feyerabend et al. (2010), Ebel et al. (2011), Bahl et al. (2014),
Málek et al. (2014), and Weng et al. (2020). To conclude, small
amounts of yttrium and boron seem to be acceptable as alloying
elements.
To summarize, in regard to the described limitations and
challenges, the present study provides a suitable set of processing
parameters for LPBF printing of CP titanium grade 1 powder,
achieving low residual porosity in the as-printed state for small
samples and high static mechanical properties of strength and
ductility in the as-printed milled state. Based on this, LPBF
printing of small CP titanium components directly usable in
applications
without
dynamic
loads
might
be
achievable.
Moreover, the present study proposes a new titanium alloy for
medical implant applications with the alloying elements oxygen,
iron, carbon, silicon, gold, boron, and yttrium as the potential
candidate to achieve a lower anisotropy after LPBF processing
and a suspected higher biocompatibility than conventional (α+β)
titanium alloys established for medical applications. Nevertheless,
further investigations are necessary for LPBF processing of this alloy.
In
addition,
the
present
knowledge
and
understanding
of
microstructure formation of yttrium-alloyed titanium alloys is
complemented, and the current knowledge gaps and frontiers
requiring further investigations are highlighted.
2 Materials and methods
2.1 LPBF
2.1.1 CP titanium powder
Spherical CP titanium powder of two production batches was
obtained from ECKART TLS GmbH, Germany, with a chemical
composition of Ti-0.174O-0.016C-0.12Fe and Ti-0.15O-0.012C-
0.19Fe and a D50 value of approximately 31 and 27 µm and
D90
value
of
approximately
48
and
42 μm,
respectively,
according to the provided inspection certiﬁcate 3.1 (EN 10204).
Consequently, both chemical compositions correspond to CP
titanium grade 1 according to ASTM F67 (0.08% carbon, 0.20%
iron, and 0.18% oxygen maximum) (ASTM International, 2013b) in
the as-received state. Powder sieving was performed under a
protective argon atmosphere using meshes with mesh widths of
45 µm and 63 μm.
2.1.2 Process parameter optimization
For volume process parameter optimization, a Doehlert design
(Doehlert,
1970)
was
used
analogous
to
the
studies
of
Perevoshchikova et al. (2017), who used this experimental design
successfully for LPBF printing of a nickel-based superalloy. Within
the present study, the effects of the laser power, scanning speed, and
hatch distance (distance between parallel scan tracks) on the
porosity was studied using the ﬁrst alloy batch (reused, sieved
powder). These process parameters varied between 40 and 360 W
(seven variations in terms of the Doehlert matrix used), 100 and
2,000 mm/s (ﬁve variations), and 50 and 130 µm (three variations),
respectively. The parameter ranges were chosen with respect to
process parameters described in the literature for LPBF printing of
CP titanium and to a process parameter set provided by the machine
manufacturer. In order to provide a comprehensive analysis, all
three parameter ranges were chosen to be rather large to cover a wide
variety of process parameters. Since it was assumed that the laser
power has the most signiﬁcant inﬂuence on the porosity, seven
variations were used for this parameter within the Doehlert design,
whereas ﬁve and three (assumed to have the least inﬂuence) were
applied for the scanning speed and hatch distance, respectively.
Cubical samples with an edge length of approximately 10 mm
(excluding printed support structures) were printed using a
SLM®125
LPBF
machine
from
SLM
Solutions
Group
AG,
Germany.
A
non-rotating
stripe
pattern
with
stripes
perpendicular to the gas ﬂow direction, a titanium substrate plate
heated to 200°C, an argon gas ﬂow velocity of 6 m/s (ﬂow velocity
measured within the piping of the LPBF machine), and a layer
thickness of 30 µm were used. Regarding the border process
parameters, which can be set independently, the laser power and
scanning speed also varied according to the Doehlert design in
conjunction with the volume process parameters. Two borders were
printed after performing the hatching of the volume. These border
process parameters are not of relevance in volume process
parameter optimization, since the border was excluded during
porosity measurements (see Section 2.4) but were studied in
order
to
obtain
a
suitable
combination.
Other
parameters
affecting border and volume processing, but which were not seen
to be relevant for the present study, were either kept according to the
values provided by the LPBF machine manufacturer or set to values
that were assumed to be appropriate for the experiment. Before the
LPBF process started, the building chamber was ﬂushed several
times with argon of purity 99.999%. The process was started with an
oxygen value of approximately 0.04%, measured by using the
machine software. Due to the comparable small amount of
powder used for printing, the surplus powder of the overﬂow
container was reused once without prior sieving during the
printing of the specimens. The hold time until continuation of
the print job is negligible as described later. The resulting porosity
was optically determined on metallographic samples as described in
Section 2.4.
In order to calculate the response surface, the procedure of
Perevoshchikova et al. (2017) was applied. A second order
polynomial function was used to describe the inﬂuence of the
three process parameters on the porosity, P:
P ! aX1 + bX2 + cX3 + dX2
1 + eX2
2 + fX2
3 + gX1X2 + hX1X3
+ iX2X3 + j,
(1)
with X1, X2, and X3 being the coded values of the scanning speed,
laser power, and hatch distance, respectively (for details on Doehlert
design, see Doehlert, 1970). The coefﬁcients a till j of Eq. 1 were
Frontiers in Bioengineering and Biotechnology
frontiersin.org
03
Haase et al.
10.3389/fbioe.2023.1260925
- paper_05 p.3: P=aX_1+bX_2+cX_3+dX_1^2+eX_2^2+fX_3^2+gX_1X_2+hX_1X_3+iX_2X_3+j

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