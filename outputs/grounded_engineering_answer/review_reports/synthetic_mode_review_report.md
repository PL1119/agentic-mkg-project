# Grounded Engineering Answer Review Report: synthetic_mode

## Question: Compare the available pressure and heat source models.
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_9c4f14978116
- Selected model: Gaussian laser heat source
- Selection rationale: Bundle may be relevant, but applicability evidence remains incomplete.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: q=2AP/(\pi R^2)\exp(-2r^2/R^2)
- Applicability: insufficient_information
- Required inputs: synthetic input temperature
- Missing information count: 3
  - Missing synthetic input temperature: Required to evaluate Gaussian laser heat source. (blocks_use=True)
  - Missing operating conditions: Applicability to specific operating conditions remains incomplete. (blocks_use=False)
  - Missing no explicit applicability evidence matched the query.: No explicit applicability evidence matched the query. (blocks_use=False)
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 2
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 3
  - paper_04 p.45 : Laser intensity is maximum at the center and is generally modeled by a Gaussian distribution.
  - paper_04 p.45 : εx ¼ vu
vx; εy ¼ vv
vy; εz ¼ vw
vz
(6)
gxy ¼ vu
vy þ vv
vx; gyz ¼ vv
vz þ vw
vy; gzx ¼ vw
vx þ vu
vz
(7)
where u, v and w represent the displacements along the x, y
and z direction. εx, εy and εz represents the normal strains in x,
y and z directions respectively and gxy, gyz and gzx represents
the shear strain in xy, yz, and zx planes respectively. The
thermal strains are considered to be equal in three directions
considering isotropic material. The sum of the incremental
plastic strain, incremental thermal strain and incremental
elastic strain gives the increment of the total strain, which is
represented as
fdεg ¼
&
dεt'
þ fdεpg þ fdεeg
(8)
The incremental stress can be mathematically represented
according to the Prandtl-Reuss ﬂow rule and Von-Mises yield
criteria as,
fdsg ¼
(
Dep
)
fdεg % ½De*fagðDTÞ
(9)
where
(
Dep
)
¼
 
½De* % ½De*
#vf
vs
*#vf
vs
*T
½Dε*
1
3G þ ET
!
(10)
where ½De* is the elasticity matrix consisting of mechanical
properties like Poisson’s ratio m and Young’s Modulus E (GPa),
ET is the local slope between stress and plastic strain of the
particular material, G represents the shear modulus (GPa) and
a is the thermal expansion. The ﬁrst part of the equation of
½Dep* is due to the elastic response of the material or recovery
of elastic response when the materials in the plastic zone. The
second term of the equation is due to the plastic ﬂow of ma-
terial, which is zero when the material is elastic zone only.
The mechanical boundary conditions in modeling and real
practical cases are very similar.
7.3.
Governing equation for thermo ﬂuid analysis
According to Mishra and Kumar [411], The governing equation
of the analysis take into account the mass, momentum and
energy transport in the powder and in the solid domain. The
equation to represent the mass transport is
Vu ¼ 0
(11)
where u represents the molten metal ﬂow velocity vector. All
the energy that is given in the form of the laser is consumed in
heating the metal and melting it and is also helpful in
compensating the heat losses to the surroundings. The
equation for the energy transport is
v
$
rCpT
%
vt
þ u:V
$
rCpT
%
¼ V:ðkVTÞ þ q
(12)
where r is the mixture density, T is the temperature, Cp is the
speciﬁc heat capacity at constant pressure, t is time and k is
the thermal conductivity. The quantities r, Cp and k are
functions of powder layer and liquid metal properties. These
properties are functions of solid and liquid metal properties in
stages of solidiﬁcation. During melting in the powder layer,
the values of r, Cp, and k are determined by averaging the
values in the liquid and powder phase.
r ¼
$
1 % fL
%
rp þ fLrL
(13)
k ¼
$
1 % fL
%
kp þ fLkL
(14)
Cp ¼ 1
r
&$
1 % fL
%
rpCpS þ fLrLCpL
'
þ Lvam
vT
(15)
In above equations, fL is the liquid fraction, rL is liquid
metal density, kL is thermal conductivity and CpL is the speciﬁc
heat capacity of liquid metal. rp is the powder layer density
and kp is the powder thermal conductivity. The eq. (15) ap-
proximates the effective speciﬁc heat capacity of the powder
layer considering the solideliquid phase change. In Eq. (15),
CpS is used as the speciﬁc heat of solid powder and is usually
considered the same as that of bulk solid. The quantity L is the
latent heat of phase change, and am is the mass fraction given
as
am ¼ 1
2
$
fLrL %
$
1 % fL
%
rp
%
$
fLrL þ
$
1 % fL
%
rp
%
(16)
The liquid fraction fL is calculated as
fL ¼
8
>
>
>
<
>
>
>
:
0
T % TS
TL % TS
1
T < TS
TS + T + TL
T > TL
(17)
In Eq. (17), TS and TL are solidus and liquidus temperatures
of the material. In the solid domain as well as the solidifying
material, the values of r, cp, and k to be used in Eq. (12) are
determined using same Eq. (13)e(15), except for using rS and kS
in place of rP and kP.
7.4.
Modelling of laser energy
LPBF process typically uses laser as a heat source to melt the
powders. It has been also noted that the laser spot has the
maximum intensity at its center and it gradually decreases
towards the periphery. The laser energy hence is modelled
generally according to the Gaussian distribution and its
equation is given as:
q ¼ 2AP
pR2 exp
!%2r2
R2
"
(18)
where P is laser power, r is radial distance from a point on
powder bed surface to the center of laser spot, R is the effec-
tive radius, A is laser energy absorptance of material.
7.5.
Numerical modelling of LPBF process
AM has brought a change in how things were done from the
beginning of designing and getting the parts to life and in
ﬁelds of innovations. AM has revolutionized many industries
by decreasing the cost and manufacturing complex compo-
nents [1,2,7]. In the design step, the designers are accompa-
nied by the latest software available in the market. The
j o u r n a l o f m a t e r i a l s r e s e a r c h a n d t e c h n o l o g y 2 0 2 2 ; 2 0 : 2 1 0 9 e2 1 7 2
2153
  - paper_04 p.45 : q=2AP/(\pi R^2)\exp(-2r^2/R^2)
- Provenance: paper_04, page 45
- Verification status: verified
- Governance status: verified
- Grounded claim count: 4
  - equation_identity: Gaussian laser heat source is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Gaussian laser heat source predicts Gaussian laser heat source. [support=directly_supported inferred=direct]
  - required_input: synthetic input temperature is a required input for Gaussian laser heat source. [support=directly_supported inferred=direct]
  - recommendation: Gaussian laser heat source recommendation state is INSUFFICIENT_INFORMATION. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Select a heat source model for SYNTHETIC_ALLOY_B with laser power and effective beam radius.
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_5fa56f22ad92
- Selected model: Gaussian laser heat source
- Selection rationale: Critical inputs are not yet sufficiently represented for direct use.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: q=2AP/(\pi R^2)\exp(-2r^2/R^2)
- Applicability: applicable
- Required inputs: synthetic input temperature
- Missing information count: 2
  - Missing synthetic input temperature: Required to evaluate Gaussian laser heat source. (blocks_use=True)
  - Missing operating conditions: Applicability to specific operating conditions remains incomplete. (blocks_use=False)
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 2
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 3
  - paper_04 p.45 : Laser intensity is maximum at the center and is generally modeled by a Gaussian distribution.
  - paper_04 p.45 : εx ¼ vu
vx; εy ¼ vv
vy; εz ¼ vw
vz
(6)
gxy ¼ vu
vy þ vv
vx; gyz ¼ vv
vz þ vw
vy; gzx ¼ vw
vx þ vu
vz
(7)
where u, v and w represent the displacements along the x, y
and z direction. εx, εy and εz represents the normal strains in x,
y and z directions respectively and gxy, gyz and gzx represents
the shear strain in xy, yz, and zx planes respectively. The
thermal strains are considered to be equal in three directions
considering isotropic material. The sum of the incremental
plastic strain, incremental thermal strain and incremental
elastic strain gives the increment of the total strain, which is
represented as
fdεg ¼
&
dεt'
þ fdεpg þ fdεeg
(8)
The incremental stress can be mathematically represented
according to the Prandtl-Reuss ﬂow rule and Von-Mises yield
criteria as,
fdsg ¼
(
Dep
)
fdεg % ½De*fagðDTÞ
(9)
where
(
Dep
)
¼
 
½De* % ½De*
#vf
vs
*#vf
vs
*T
½Dε*
1
3G þ ET
!
(10)
where ½De* is the elasticity matrix consisting of mechanical
properties like Poisson’s ratio m and Young’s Modulus E (GPa),
ET is the local slope between stress and plastic strain of the
particular material, G represents the shear modulus (GPa) and
a is the thermal expansion. The ﬁrst part of the equation of
½Dep* is due to the elastic response of the material or recovery
of elastic response when the materials in the plastic zone. The
second term of the equation is due to the plastic ﬂow of ma-
terial, which is zero when the material is elastic zone only.
The mechanical boundary conditions in modeling and real
practical cases are very similar.
7.3.
Governing equation for thermo ﬂuid analysis
According to Mishra and Kumar [411], The governing equation
of the analysis take into account the mass, momentum and
energy transport in the powder and in the solid domain. The
equation to represent the mass transport is
Vu ¼ 0
(11)
where u represents the molten metal ﬂow velocity vector. All
the energy that is given in the form of the laser is consumed in
heating the metal and melting it and is also helpful in
compensating the heat losses to the surroundings. The
equation for the energy transport is
v
$
rCpT
%
vt
þ u:V
$
rCpT
%
¼ V:ðkVTÞ þ q
(12)
where r is the mixture density, T is the temperature, Cp is the
speciﬁc heat capacity at constant pressure, t is time and k is
the thermal conductivity. The quantities r, Cp and k are
functions of powder layer and liquid metal properties. These
properties are functions of solid and liquid metal properties in
stages of solidiﬁcation. During melting in the powder layer,
the values of r, Cp, and k are determined by averaging the
values in the liquid and powder phase.
r ¼
$
1 % fL
%
rp þ fLrL
(13)
k ¼
$
1 % fL
%
kp þ fLkL
(14)
Cp ¼ 1
r
&$
1 % fL
%
rpCpS þ fLrLCpL
'
þ Lvam
vT
(15)
In above equations, fL is the liquid fraction, rL is liquid
metal density, kL is thermal conductivity and CpL is the speciﬁc
heat capacity of liquid metal. rp is the powder layer density
and kp is the powder thermal conductivity. The eq. (15) ap-
proximates the effective speciﬁc heat capacity of the powder
layer considering the solideliquid phase change. In Eq. (15),
CpS is used as the speciﬁc heat of solid powder and is usually
considered the same as that of bulk solid. The quantity L is the
latent heat of phase change, and am is the mass fraction given
as
am ¼ 1
2
$
fLrL %
$
1 % fL
%
rp
%
$
fLrL þ
$
1 % fL
%
rp
%
(16)
The liquid fraction fL is calculated as
fL ¼
8
>
>
>
<
>
>
>
:
0
T % TS
TL % TS
1
T < TS
TS + T + TL
T > TL
(17)
In Eq. (17), TS and TL are solidus and liquidus temperatures
of the material. In the solid domain as well as the solidifying
material, the values of r, cp, and k to be used in Eq. (12) are
determined using same Eq. (13)e(15), except for using rS and kS
in place of rP and kP.
7.4.
Modelling of laser energy
LPBF process typically uses laser as a heat source to melt the
powders. It has been also noted that the laser spot has the
maximum intensity at its center and it gradually decreases
towards the periphery. The laser energy hence is modelled
generally according to the Gaussian distribution and its
equation is given as:
q ¼ 2AP
pR2 exp
!%2r2
R2
"
(18)
where P is laser power, r is radial distance from a point on
powder bed surface to the center of laser spot, R is the effec-
tive radius, A is laser energy absorptance of material.
7.5.
Numerical modelling of LPBF process
AM has brought a change in how things were done from the
beginning of designing and getting the parts to life and in
ﬁelds of innovations. AM has revolutionized many industries
by decreasing the cost and manufacturing complex compo-
nents [1,2,7]. In the design step, the designers are accompa-
nied by the latest software available in the market. The
j o u r n a l o f m a t e r i a l s r e s e a r c h a n d t e c h n o l o g y 2 0 2 2 ; 2 0 : 2 1 0 9 e2 1 7 2
2153
  - paper_04 p.45 : q=2AP/(\pi R^2)\exp(-2r^2/R^2)
- Provenance: paper_04, page 45
- Verification status: verified
- Governance status: verified
- Grounded claim count: 4
  - equation_identity: Gaussian laser heat source is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Gaussian laser heat source predicts Gaussian laser heat source. [support=directly_supported inferred=direct]
  - required_input: synthetic input temperature is a required input for Gaussian laser heat source. [support=directly_supported inferred=direct]
  - recommendation: Gaussian laser heat source recommendation state is POTENTIALLY_SUITABLE. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Retrieve the implementation procedure for the recoil pressure model.
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_e8c061faaa77
- Selected model: Evaporation recoil force
- Selection rationale: Bundle may be relevant, but applicability evidence remains incomplete.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Applicability: insufficient_information
- Required inputs: None
- Missing information count: 3
  - Missing units: No explicit units were preserved for one or more relevant quantities. (blocks_use=False)
  - Missing operating conditions: Applicability to specific operating conditions remains incomplete. (blocks_use=False)
  - Missing no explicit applicability evidence matched the query.: No explicit applicability evidence matched the query. (blocks_use=False)
- Implementation plan: present (non-executable)
  - Step 1: Collect the source-scoped inputs and parameters needed to evaluate Evaporation recoil force.
  - Step 2: Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.
- Invalidity conditions: 0
- Limitations: 2
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 4
  - paper_03 p.3 : An additional force per unit mass associated with recoil pressure is included in the momentum equation.
  - paper_03 p.3 : 380 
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
  - paper_03 p.3 : with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger
  - paper_03 p.3 : F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Provenance: paper_03, page 3, paper_03_p003_displayed_equation_035e8afa76
- Verification status: verified
- Governance status: verified
- Grounded claim count: 3
  - equation_identity: Evaporation recoil force is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Evaporation recoil force predicts Evaporation recoil force. [support=directly_supported inferred=direct]
  - recommendation: Evaporation recoil force recommendation state is INSUFFICIENT_INFORMATION. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Find a heat source model for SYNTHETIC_ALLOY_Z.
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_2d8d7ed6c32a
- Selected model: None
- Selection rationale: No governed model selected.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: None
- Applicability: insufficient_information
- Required inputs: None
- Missing information count: 0
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 2
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 0
- Provenance: None
- Verification status: None
- Governance status: None
- Grounded claim count: 0
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Determine whether the recoil pressure model is valid at 3000 K.
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_13f49e8a77b0
- Selected model: Evaporation recoil force
- Selection rationale: Bundle may be relevant, but applicability evidence remains incomplete.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Applicability: insufficient_information
- Required inputs: None
- Missing information count: 2
  - Missing units: No explicit units were preserved for one or more relevant quantities. (blocks_use=False)
  - Missing applicability evidence is incomplete for at least one requested constraint.: Applicability evidence is incomplete for at least one requested constraint. (blocks_use=False)
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 3
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
  - No compatible structured validity range is documented.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 4
  - paper_03 p.3 : An additional force per unit mass associated with recoil pressure is included in the momentum equation.
  - paper_03 p.3 : 380 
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
  - paper_03 p.3 : with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger
  - paper_03 p.3 : F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Provenance: paper_03, page 3, paper_03_p003_displayed_equation_035e8afa76
- Verification status: verified
- Governance status: verified
- Grounded claim count: 3
  - equation_identity: Evaporation recoil force is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Evaporation recoil force predicts Evaporation recoil force. [support=directly_supported inferred=direct]
  - recommendation: Evaporation recoil force recommendation state is INSUFFICIENT_INFORMATION. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Show invalidity conditions for the recoil pressure model.
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_23184d620521
- Selected model: Evaporation recoil force
- Selection rationale: Bundle may be relevant, but applicability evidence remains incomplete.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Applicability: insufficient_information
- Required inputs: None
- Missing information count: 3
  - Missing units: No explicit units were preserved for one or more relevant quantities. (blocks_use=False)
  - Missing operating conditions: Applicability to specific operating conditions remains incomplete. (blocks_use=False)
  - Missing no explicit applicability evidence matched the query.: No explicit applicability evidence matched the query. (blocks_use=False)
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 2
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 4
  - paper_03 p.3 : An additional force per unit mass associated with recoil pressure is included in the momentum equation.
  - paper_03 p.3 : 380 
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
  - paper_03 p.3 : with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger
  - paper_03 p.3 : F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Provenance: paper_03, page 3, paper_03_p003_displayed_equation_035e8afa76
- Verification status: verified
- Governance status: verified
- Grounded claim count: 3
  - equation_identity: Evaporation recoil force is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Evaporation recoil force predicts Evaporation recoil force. [support=directly_supported inferred=direct]
  - recommendation: Evaporation recoil force recommendation state is INSUFFICIENT_INFORMATION. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Is the recoil pressure model applicable to SYNTHETIC_ALLOY_A?
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_e700a8c418e7
- Selected model: Evaporation recoil force
- Selection rationale: Bundle is governed, evidence-backed, and not explicitly incompatible with the query.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Applicability: applicable
- Required inputs: None
- Missing information count: 2
  - Missing units: No explicit units were preserved for one or more relevant quantities. (blocks_use=False)
  - Missing operating conditions: Applicability to specific operating conditions remains incomplete. (blocks_use=False)
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 2
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 4
  - paper_03 p.3 : An additional force per unit mass associated with recoil pressure is included in the momentum equation.
  - paper_03 p.3 : 380 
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
  - paper_03 p.3 : with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger
  - paper_03 p.3 : F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Provenance: paper_03, page 3, paper_03_p003_displayed_equation_035e8afa76
- Verification status: verified
- Governance status: verified
- Grounded claim count: 3
  - equation_identity: Evaporation recoil force is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Evaporation recoil force predicts Evaporation recoil force. [support=directly_supported inferred=direct]
  - recommendation: Evaporation recoil force recommendation state is RECOMMENDED. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Identify missing inputs for the recoil pressure model.
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_77320675afe6
- Selected model: Evaporation recoil force
- Selection rationale: Bundle may be relevant, but applicability evidence remains incomplete.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Applicability: insufficient_information
- Required inputs: None
- Missing information count: 3
  - Missing units: No explicit units were preserved for one or more relevant quantities. (blocks_use=False)
  - Missing operating conditions: Applicability to specific operating conditions remains incomplete. (blocks_use=False)
  - Missing no explicit applicability evidence matched the query.: No explicit applicability evidence matched the query. (blocks_use=False)
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 2
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 4
  - paper_03 p.3 : An additional force per unit mass associated with recoil pressure is included in the momentum equation.
  - paper_03 p.3 : 380 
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
  - paper_03 p.3 : with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger
  - paper_03 p.3 : F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Provenance: paper_03, page 3, paper_03_p003_displayed_equation_035e8afa76
- Verification status: verified
- Governance status: verified
- Grounded claim count: 3
  - equation_identity: Evaporation recoil force is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Evaporation recoil force predicts Evaporation recoil force. [support=directly_supported inferred=direct]
  - recommendation: Evaporation recoil force recommendation state is INSUFFICIENT_INFORMATION. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Find a corrosion fatigue crack propagation model for titanium.
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_f1ce789b33f8
- Selected model: None
- Selection rationale: No governed model selected.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: None
- Applicability: insufficient_information
- Required inputs: None
- Missing information count: 0
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 2
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 0
- Provenance: None
- Verification status: None
- Governance status: None
- Grounded claim count: 0
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Find a pressure equation for SYNTHETIC_ALLOY_A at 1200 K.
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_b1dfc01038cc
- Selected model: Gaussian laser heat source
- Selection rationale: Bundle may be relevant, but applicability evidence remains incomplete.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: q=2AP/(\pi R^2)\exp(-2r^2/R^2)
- Applicability: insufficient_information
- Required inputs: synthetic input temperature
- Missing information count: 2
  - Missing synthetic input temperature: Required to evaluate Gaussian laser heat source. (blocks_use=True)
  - Missing applicability evidence is incomplete for at least one requested constraint.: Applicability evidence is incomplete for at least one requested constraint. (blocks_use=False)
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 3
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
  - No compatible structured validity range is documented.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 3
  - paper_04 p.45 : Laser intensity is maximum at the center and is generally modeled by a Gaussian distribution.
  - paper_04 p.45 : εx ¼ vu
vx; εy ¼ vv
vy; εz ¼ vw
vz
(6)
gxy ¼ vu
vy þ vv
vx; gyz ¼ vv
vz þ vw
vy; gzx ¼ vw
vx þ vu
vz
(7)
where u, v and w represent the displacements along the x, y
and z direction. εx, εy and εz represents the normal strains in x,
y and z directions respectively and gxy, gyz and gzx represents
the shear strain in xy, yz, and zx planes respectively. The
thermal strains are considered to be equal in three directions
considering isotropic material. The sum of the incremental
plastic strain, incremental thermal strain and incremental
elastic strain gives the increment of the total strain, which is
represented as
fdεg ¼
&
dεt'
þ fdεpg þ fdεeg
(8)
The incremental stress can be mathematically represented
according to the Prandtl-Reuss ﬂow rule and Von-Mises yield
criteria as,
fdsg ¼
(
Dep
)
fdεg % ½De*fagðDTÞ
(9)
where
(
Dep
)
¼
 
½De* % ½De*
#vf
vs
*#vf
vs
*T
½Dε*
1
3G þ ET
!
(10)
where ½De* is the elasticity matrix consisting of mechanical
properties like Poisson’s ratio m and Young’s Modulus E (GPa),
ET is the local slope between stress and plastic strain of the
particular material, G represents the shear modulus (GPa) and
a is the thermal expansion. The ﬁrst part of the equation of
½Dep* is due to the elastic response of the material or recovery
of elastic response when the materials in the plastic zone. The
second term of the equation is due to the plastic ﬂow of ma-
terial, which is zero when the material is elastic zone only.
The mechanical boundary conditions in modeling and real
practical cases are very similar.
7.3.
Governing equation for thermo ﬂuid analysis
According to Mishra and Kumar [411], The governing equation
of the analysis take into account the mass, momentum and
energy transport in the powder and in the solid domain. The
equation to represent the mass transport is
Vu ¼ 0
(11)
where u represents the molten metal ﬂow velocity vector. All
the energy that is given in the form of the laser is consumed in
heating the metal and melting it and is also helpful in
compensating the heat losses to the surroundings. The
equation for the energy transport is
v
$
rCpT
%
vt
þ u:V
$
rCpT
%
¼ V:ðkVTÞ þ q
(12)
where r is the mixture density, T is the temperature, Cp is the
speciﬁc heat capacity at constant pressure, t is time and k is
the thermal conductivity. The quantities r, Cp and k are
functions of powder layer and liquid metal properties. These
properties are functions of solid and liquid metal properties in
stages of solidiﬁcation. During melting in the powder layer,
the values of r, Cp, and k are determined by averaging the
values in the liquid and powder phase.
r ¼
$
1 % fL
%
rp þ fLrL
(13)
k ¼
$
1 % fL
%
kp þ fLkL
(14)
Cp ¼ 1
r
&$
1 % fL
%
rpCpS þ fLrLCpL
'
þ Lvam
vT
(15)
In above equations, fL is the liquid fraction, rL is liquid
metal density, kL is thermal conductivity and CpL is the speciﬁc
heat capacity of liquid metal. rp is the powder layer density
and kp is the powder thermal conductivity. The eq. (15) ap-
proximates the effective speciﬁc heat capacity of the powder
layer considering the solideliquid phase change. In Eq. (15),
CpS is used as the speciﬁc heat of solid powder and is usually
considered the same as that of bulk solid. The quantity L is the
latent heat of phase change, and am is the mass fraction given
as
am ¼ 1
2
$
fLrL %
$
1 % fL
%
rp
%
$
fLrL þ
$
1 % fL
%
rp
%
(16)
The liquid fraction fL is calculated as
fL ¼
8
>
>
>
<
>
>
>
:
0
T % TS
TL % TS
1
T < TS
TS + T + TL
T > TL
(17)
In Eq. (17), TS and TL are solidus and liquidus temperatures
of the material. In the solid domain as well as the solidifying
material, the values of r, cp, and k to be used in Eq. (12) are
determined using same Eq. (13)e(15), except for using rS and kS
in place of rP and kP.
7.4.
Modelling of laser energy
LPBF process typically uses laser as a heat source to melt the
powders. It has been also noted that the laser spot has the
maximum intensity at its center and it gradually decreases
towards the periphery. The laser energy hence is modelled
generally according to the Gaussian distribution and its
equation is given as:
q ¼ 2AP
pR2 exp
!%2r2
R2
"
(18)
where P is laser power, r is radial distance from a point on
powder bed surface to the center of laser spot, R is the effec-
tive radius, A is laser energy absorptance of material.
7.5.
Numerical modelling of LPBF process
AM has brought a change in how things were done from the
beginning of designing and getting the parts to life and in
ﬁelds of innovations. AM has revolutionized many industries
by decreasing the cost and manufacturing complex compo-
nents [1,2,7]. In the design step, the designers are accompa-
nied by the latest software available in the market. The
j o u r n a l o f m a t e r i a l s r e s e a r c h a n d t e c h n o l o g y 2 0 2 2 ; 2 0 : 2 1 0 9 e2 1 7 2
2153
  - paper_04 p.45 : q=2AP/(\pi R^2)\exp(-2r^2/R^2)
- Provenance: paper_04, page 45
- Verification status: verified
- Governance status: verified
- Grounded claim count: 4
  - equation_identity: Gaussian laser heat source is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Gaussian laser heat source predicts Gaussian laser heat source. [support=directly_supported inferred=direct]
  - required_input: synthetic input temperature is a required input for Gaussian laser heat source. [support=directly_supported inferred=direct]
  - recommendation: Gaussian laser heat source recommendation state is INSUFFICIENT_INFORMATION. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: What inputs are required to evaluate the Gaussian laser heat source model?
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_cb058aca7dbb
- Selected model: Gaussian laser heat source
- Selection rationale: Bundle may be relevant, but applicability evidence remains incomplete.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: q=2AP/(\pi R^2)\exp(-2r^2/R^2)
- Applicability: insufficient_information
- Required inputs: synthetic input temperature
- Missing information count: 3
  - Missing synthetic input temperature: Required to evaluate Gaussian laser heat source. (blocks_use=True)
  - Missing operating conditions: Applicability to specific operating conditions remains incomplete. (blocks_use=False)
  - Missing no explicit applicability evidence matched the query.: No explicit applicability evidence matched the query. (blocks_use=False)
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 2
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 3
  - paper_04 p.45 : Laser intensity is maximum at the center and is generally modeled by a Gaussian distribution.
  - paper_04 p.45 : εx ¼ vu
vx; εy ¼ vv
vy; εz ¼ vw
vz
(6)
gxy ¼ vu
vy þ vv
vx; gyz ¼ vv
vz þ vw
vy; gzx ¼ vw
vx þ vu
vz
(7)
where u, v and w represent the displacements along the x, y
and z direction. εx, εy and εz represents the normal strains in x,
y and z directions respectively and gxy, gyz and gzx represents
the shear strain in xy, yz, and zx planes respectively. The
thermal strains are considered to be equal in three directions
considering isotropic material. The sum of the incremental
plastic strain, incremental thermal strain and incremental
elastic strain gives the increment of the total strain, which is
represented as
fdεg ¼
&
dεt'
þ fdεpg þ fdεeg
(8)
The incremental stress can be mathematically represented
according to the Prandtl-Reuss ﬂow rule and Von-Mises yield
criteria as,
fdsg ¼
(
Dep
)
fdεg % ½De*fagðDTÞ
(9)
where
(
Dep
)
¼
 
½De* % ½De*
#vf
vs
*#vf
vs
*T
½Dε*
1
3G þ ET
!
(10)
where ½De* is the elasticity matrix consisting of mechanical
properties like Poisson’s ratio m and Young’s Modulus E (GPa),
ET is the local slope between stress and plastic strain of the
particular material, G represents the shear modulus (GPa) and
a is the thermal expansion. The ﬁrst part of the equation of
½Dep* is due to the elastic response of the material or recovery
of elastic response when the materials in the plastic zone. The
second term of the equation is due to the plastic ﬂow of ma-
terial, which is zero when the material is elastic zone only.
The mechanical boundary conditions in modeling and real
practical cases are very similar.
7.3.
Governing equation for thermo ﬂuid analysis
According to Mishra and Kumar [411], The governing equation
of the analysis take into account the mass, momentum and
energy transport in the powder and in the solid domain. The
equation to represent the mass transport is
Vu ¼ 0
(11)
where u represents the molten metal ﬂow velocity vector. All
the energy that is given in the form of the laser is consumed in
heating the metal and melting it and is also helpful in
compensating the heat losses to the surroundings. The
equation for the energy transport is
v
$
rCpT
%
vt
þ u:V
$
rCpT
%
¼ V:ðkVTÞ þ q
(12)
where r is the mixture density, T is the temperature, Cp is the
speciﬁc heat capacity at constant pressure, t is time and k is
the thermal conductivity. The quantities r, Cp and k are
functions of powder layer and liquid metal properties. These
properties are functions of solid and liquid metal properties in
stages of solidiﬁcation. During melting in the powder layer,
the values of r, Cp, and k are determined by averaging the
values in the liquid and powder phase.
r ¼
$
1 % fL
%
rp þ fLrL
(13)
k ¼
$
1 % fL
%
kp þ fLkL
(14)
Cp ¼ 1
r
&$
1 % fL
%
rpCpS þ fLrLCpL
'
þ Lvam
vT
(15)
In above equations, fL is the liquid fraction, rL is liquid
metal density, kL is thermal conductivity and CpL is the speciﬁc
heat capacity of liquid metal. rp is the powder layer density
and kp is the powder thermal conductivity. The eq. (15) ap-
proximates the effective speciﬁc heat capacity of the powder
layer considering the solideliquid phase change. In Eq. (15),
CpS is used as the speciﬁc heat of solid powder and is usually
considered the same as that of bulk solid. The quantity L is the
latent heat of phase change, and am is the mass fraction given
as
am ¼ 1
2
$
fLrL %
$
1 % fL
%
rp
%
$
fLrL þ
$
1 % fL
%
rp
%
(16)
The liquid fraction fL is calculated as
fL ¼
8
>
>
>
<
>
>
>
:
0
T % TS
TL % TS
1
T < TS
TS + T + TL
T > TL
(17)
In Eq. (17), TS and TL are solidus and liquidus temperatures
of the material. In the solid domain as well as the solidifying
material, the values of r, cp, and k to be used in Eq. (12) are
determined using same Eq. (13)e(15), except for using rS and kS
in place of rP and kP.
7.4.
Modelling of laser energy
LPBF process typically uses laser as a heat source to melt the
powders. It has been also noted that the laser spot has the
maximum intensity at its center and it gradually decreases
towards the periphery. The laser energy hence is modelled
generally according to the Gaussian distribution and its
equation is given as:
q ¼ 2AP
pR2 exp
!%2r2
R2
"
(18)
where P is laser power, r is radial distance from a point on
powder bed surface to the center of laser spot, R is the effec-
tive radius, A is laser energy absorptance of material.
7.5.
Numerical modelling of LPBF process
AM has brought a change in how things were done from the
beginning of designing and getting the parts to life and in
ﬁelds of innovations. AM has revolutionized many industries
by decreasing the cost and manufacturing complex compo-
nents [1,2,7]. In the design step, the designers are accompa-
nied by the latest software available in the market. The
j o u r n a l o f m a t e r i a l s r e s e a r c h a n d t e c h n o l o g y 2 0 2 2 ; 2 0 : 2 1 0 9 e2 1 7 2
2153
  - paper_04 p.45 : q=2AP/(\pi R^2)\exp(-2r^2/R^2)
- Provenance: paper_04, page 45
- Verification status: verified
- Governance status: verified
- Grounded claim count: 4
  - equation_identity: Gaussian laser heat source is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Gaussian laser heat source predicts Gaussian laser heat source. [support=directly_supported inferred=direct]
  - required_input: synthetic input temperature is a required input for Gaussian laser heat source. [support=directly_supported inferred=direct]
  - recommendation: Gaussian laser heat source recommendation state is INSUFFICIENT_INFORMATION. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes

## Question: Is the recoil pressure model valid at 1800 K for SYNTHETIC_ALLOY_A?
- Outcome: SYNTHETIC_EVALUATION_ONLY
- Retrieval result: engr_result_333cf1dbf34d
- Selected model: Evaporation recoil force
- Selection rationale: Bundle may be relevant, but applicability evidence remains incomplete.
- Summary: SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE.
- Equation: F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Applicability: insufficient_information
- Required inputs: None
- Missing information count: 2
  - Missing units: No explicit units were preserved for one or more relevant quantities. (blocks_use=False)
  - Missing applicability evidence is incomplete for at least one requested constraint.: Applicability evidence is incomplete for at least one requested constraint. (blocks_use=False)
- Implementation plan: not available
- Invalidity conditions: 0
- Limitations: 3
  - This answer uses only retrieved governed engineering support bundles.
  - No numerical prediction has been executed.
  - No compatible structured validity range is documented.
- Warnings: 2
  - Synthetic evaluation mode is active. Results are not production knowledge.
  - SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE
- Evidence citations: 4
  - paper_03 p.3 : An additional force per unit mass associated with recoil pressure is included in the momentum equation.
  - paper_03 p.3 : 380 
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
  - paper_03 p.3 : with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger
  - paper_03 p.3 : F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i
- Provenance: paper_03, page 3, paper_03_p003_displayed_equation_035e8afa76
- Verification status: verified
- Governance status: verified
- Grounded claim count: 3
  - equation_identity: Evaporation recoil force is the selected engineering model under discussion. [support=directly_supported inferred=direct]
  - prediction_target: Evaporation recoil force predicts Evaporation recoil force. [support=directly_supported inferred=direct]
  - recommendation: Evaporation recoil force recommendation state is INSUFFICIENT_INFORMATION. [support=inferred_from_supported_structure inferred=inferred]
- Legacy comparison: engineering=SYNTHETIC_EVALUATION_ONLY legacy=grounded
- Human review required: yes
