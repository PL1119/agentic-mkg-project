# Review Packet: Three-dimensional heat conduction equation

## 1. Record identity
- Proposal ID: `proposal_5abded670850`
- Record ID: `ekr_eq_65d26d873326`
- Name: Three-dimensional heat conduction equation

## 2. Source paper and provenance
- Paper: `paper_04`
- Page: `44`
- Section: `7.1 Governing equation for heat transfer analysis`
- Chunk: `None`

## 3. Equation/model
k_m\nabla^2T=\rho C_p(\partial T/\partial t-V\partial T/\partial y)

## 4. What it represents
Represents the source-scoped behavior associated with heat conduction.

## 5. Why it matters
Computes or represents three-dimensional heat conduction equation.

## 6. Inputs and outputs
- temperature
- thermal conductivity
- Three-dimensional heat conduction equation

## 7. Variable and parameter definitions
- T: temperature
- k_m: thermal conductivity

## 8. Assumptions

## 9. Applicability
- Regime: Source-scoped context involving heat conduction

## 10. Validity and invalidity

## 11. Implementation guidance
- Step 1: Collect the source-scoped inputs and parameters needed to evaluate Three-dimensional heat conduction equation.
- Step 2: Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.

## 12. Evidence excerpts
- paper_04 p.44: The heat conduction governing equation in three dimensions determines temperature history in the deposited material and powder bed.
- paper_04 p.44: computed tomography (CT) has been used to study the effect
of metallurgical defects that critically inﬂuence the aniso-
tropic fatigue resistance of additively manufactured parts
under cyclic loading [400]. Based on X-ray CT data, extreme
value statistics were utilized to forecast the anticipated
defect population in the critical near-surface region of fa-
tigue samples. The elevated temp cyclic loading governed
low cycle fatigue experiments of a laser powder bead fused
AlSi10Mg
alloy
were
investigated
by
Bao
et
al.
[401].
Following stress relief (2 h at 300 !C), three temperatures
(100 !C, 250 !C, and 400 !C) and two cyclic loading waveforms
(standard triangular and dwell-type trapezoidal waveforms)
were used to investigate both the mechanical response and
related microstructural changes of this additively manufac-
tured (AM) aluminum alloy. The bulk mechanical reactions
were found to soften in a cyclic pattern, with less stress
relaxation and less energy wasted per cycle.
Zhang et al. [402] studied the high-cycle and very-high-
cycle fatigue lifetime prediction of additively manufactured
AlSi10Mg via the crystal plasticity ﬁnite element method. The
fatigue life of the sample with defects is much lower than that
without defects. 0! specimens have a better fatigue perfor-
mance than 90! ones. This work is beneﬁcial in determining
the fatigue lifetime and helps to improve the fatigue behavior
of AlSi10Mg. The population, morphology, and dimensions of
porosity, as well as the lack of fusion defects, were all quan-
tiﬁed
using
high-resolution
synchrotron
radiation
X-ray
computed tomography (CT). The larger-sized ﬂaws in the LPBF
product alloy are more essential for crack initiation than the
grains, resulting in low fatigue resistance and a wide variation
in fatigue life. Using a combination of statistics of extremes
and the Murakami model, the fatigue strength was then
evaluated in terms of the defect population [403]. In situ X-ray
imaging was used to assess fatigue fracture propagation from
various ﬂaws in an additively made AlSi10Mg alloy [404]. The
crack propagation phase was estimated to account for 35e60%
of overall fatigue life, with a greater proportion at high stress
amplitudes. Ravi et al. studied the crack closure mechanism of
an additively generated, naturally occurring, tortuous, 3D
microstructurally small fatigue crack (SFC) in Inconel 718. In-
situ non-destructive characterization employing high-energy
X-ray diffraction techniques is used to track the evolution of
the 3D microstructure and micromechanical response in the
crack front region. Based on the stress state of twelve grains
examined at the crack tip, the crack closure events of the SFC
front were found to be spatially diverse in terms of loading
progression driven by the local stress state of the grains [405].
Choo et al. [406] used in-situ synchrotron x-ray computed
microtomography study methodologies to investigate the
deformation and fracture behavior of a laser powder bed
fusion produced stainless steel. Using high-resolution syn-
chrotron x-ray computed microtomography, the tensile plas-
tic deformation and fracture behavior of a laser powder bed
fusion treated 316 L stainless steel alloy were examined in situ
(sXCT).
Hu et al. investigated the effect of in-situ micro-rolling on
the strength and ductility of the part fabricated by wire arc
hybrid additive manufacturing [407]. The WAAM processed
part comprised higher defects, whereas, after micro-rolling,
the defects were removed and microstructure also improved,
improving the mechanical properties of parts. Nezhadfar et al.
[408] studied the structural integrity and effects of build
orientation on microstructure, porosity, and fatigue behavior
of additively manufactured aluminum alloys. Xie et al. [409]
studied
the
effect
of
rolling
on
the
WAAM
processed
AleMgeMn alloy. The results show that advanced HRAM can
result in signiﬁcant grain reﬁnement and enhance the mate-
rial failure resistance compared with standard WAAM.
7.
Numerical modelling, optimization, and
machine learning techniques
7.1.
Governing equation for heat transfer analysis
Shiva et al. [410] elaborated for heat transfer analysis;
generally, heat input is taken under the Gaussian distribu-
tion, and the losses due to convection and radiation are also
accounted for. The transient thermal analysis must deter-
mine the temperature history at each speciﬁc point of the
deposited material over the substrate and across the powder
bed. The heat conduction governing equation in three di-
mensions is given as
km
!v2T
vx2 þ v2T
vy2 þ v2T
vz2
"
¼ rCp
!vT
vt % V vT
vy
"
(2)
where V is the velocity vector (m s%1), r is the density of the
material (kg m%1), Cp represents the speciﬁc heat (J kg%1 K%1), T
is the temperature (K), km represents the thermal conductivity
(W m%1 K%1). The thermal conductivity which will compensate
the ﬂow of ﬂuid in the molten metal is given as
km ¼
#
ko; T < Tm
ko þ k0; T & Tm
(3)
where Tm represents the melting point of the material, k’ is
used in the thermal model as the additional value for the
convection heat transfer capability and ko represents the
thermal conductivity of the materials used. The natural
boundary condition is mathematically represented as
kn
vT
vn % q þ hðT % ToÞ þ sε
$
T4 % To
4%
¼ 0
(4)
where s represents the StefaneBoltzmann constant, ε repre-
sents the emissivity, kn is thermal conductivity (W m%1K%1)
normal to the surface, q is the imposed heat ﬂux onto the
surface (W), h is the convection heat transfer coefﬁcient
(Wm%2K%1) and To is the ambient temperature (K). The initial
condition is set to be t ¼ 0 for the analysis of transient heat
transfer as
Tðx; y; z; 0Þ ¼ T0
(5)
where T0 represents the initial temperature (K).
7.2.
Governing equation of mechanical analysis
The mechanical analysis is usually carried out by a method
including the incremental variation of stress and strain. In
cartesian coordinates, the relation for the strain-displacement
is given as
j o u r n a l o f m a t e r i a l s r e s e a r c h a n d t e c h n o l o g y 2 0 2 2 ; 2 0 : 2 1 0 9 e2 1 7 2
2152
- paper_04 p.44: k_m\nabla^2T=\rho C_p(\partial T/\partial t-V\partial T/\partial y)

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