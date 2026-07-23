# SYNTHETIC EVALUATION - NOT APPROVED SCIENTIFIC KNOWLEDGE

# Grounded Engineering Answer

## Answer status
SYNTHETIC_EVALUATION_ONLY

## Recommended model or equation
Gaussian laser heat source

## What it predicts
Gaussian laser heat source

## Why it is relevant
Computes or represents gaussian laser heat source.

## Applicability to the user's conditions
insufficient_information

## Required inputs
- synthetic input temperature

## Missing information
- synthetic input temperature: Required to evaluate Gaussian laser heat source.
- applicability evidence is incomplete for at least one requested constraint.: Applicability evidence is incomplete for at least one requested constraint.

## Validity and invalidity conditions
- Valid when: synthetic valid under steady state

## Numerical and implementation cautions
- Do not assume unsupported units, calibration constants, or validity ranges.
- This step is inferred from the source packet and is not yet authoritative.

## Alternatives
- Gaussian laser heat source: INSUFFICIENT_INFORMATION
- Evaporation recoil force: INSUFFICIENT_INFORMATION

## Evidence and provenance
- paper_04 p.45: Laser intensity is maximum at the center and is generally modeled by a Gaussian distribution.
- paper_04 p.45: εx ¼ vu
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
- paper_04 p.45: q=2AP/(\pi R^2)\exp(-2r^2/R^2)

## Verification and governance status
- Verification: verified
- Governance: verified

## Limitations
- This answer uses only retrieved governed engineering support bundles.
- No numerical prediction has been executed.
- No compatible structured validity range is documented.