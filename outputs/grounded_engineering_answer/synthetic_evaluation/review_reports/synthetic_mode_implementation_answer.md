# SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE

# Grounded Engineering Answer

## Answer status
SYNTHETIC_EVALUATION_ONLY

## Recommended model or equation
Evaporation recoil force

## What it predicts
Evaporation recoil force

## Why it is relevant
Computes or represents evaporation recoil force.

## Applicability to the user's conditions
insufficient_information

## Missing information
- units: No explicit units were preserved for one or more relevant quantities.
- operating conditions: Applicability to specific operating conditions remains incomplete.
- no explicit applicability evidence matched the query.: No explicit applicability evidence matched the query.

## How to apply it
Non-executable implementation guidance:
- Step 1: Collect the source-scoped inputs and parameters needed to evaluate Evaporation recoil force.
- Step 2: Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.

## Numerical and implementation cautions
- Do not assume unsupported units, calibration constants, or validity ranges.
- This step is inferred from the source packet and is not yet authoritative.

## Alternatives
- Evaporation recoil force: INSUFFICIENT_INFORMATION

## Evidence and provenance
- paper_03 p.3: An additional force per unit mass associated with recoil pressure is included in the momentum equation.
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
- paper_03 p.3: with a smoothing length of h = 1.2dx for the SPH kernel in all simulations. Due to numerical stability reasons, h has a larger
- paper_03 p.3: F_i^{evap}=-(1/m_i)\hat{p}_i(T)A_i n_i

## Verification and governance status
- Verification: verified
- Governance: verified

## Limitations
- This answer uses only retrieved governed engineering support bundles.
- No numerical prediction has been executed.