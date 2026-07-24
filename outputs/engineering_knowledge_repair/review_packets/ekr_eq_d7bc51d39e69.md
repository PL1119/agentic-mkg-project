# Evidence Repair Review: Temperature-dependent recoil pressure

## 1. Candidate identity
- Candidate record ID: `ekr_eq_d7bc51d39e69`
- Source proposal ID: `proposal_4a55d1e7f01b`
- Source verification result ID: `ver_d5763c79191a`
- Source controller decision ID: `controller_decision_84ed859d872a`
- Review-only promotion packet: `outputs/engineering_knowledge_promotion/review_packets/proposal_4a55d1e7f01b.json`

## 2. Equation/model
\hat{p}(T)=0.54P_a\exp[-H_vM_m/R(1/T-1/T_v)]

## 3. Scientific purpose
Compute the temperature-dependent recoil-pressure term used in the LPBF SPH simulation.

## 4. Why it matters
Represents recoil pressure induced by evaporation at the melt-pool surface.

## 5. Required inputs
- T: Surface-particle temperature
- T_v: Material boiling temperature
- P_a: Ambient pressure
- H_v: Enthalpy of evaporation
- M_m: Molar weight
- R: Molar gas constant

## 6. Produced outputs
- Temperature-dependent recoil pressure: UNKNOWN

## 7. Variables and parameters
- T: Surface-particle temperature; unit=UNKNOWN
- T_v: Material boiling temperature; unit=UNKNOWN
- P_a: Ambient pressure; unit=UNKNOWN
- H_v: Enthalpy of evaporation; unit=UNKNOWN
- M_m: Molar weight; unit=UNKNOWN
- R: Molar gas constant; unit=UNKNOWN

## 8. Units
- Units readiness: `UNKNOWN`

## 9. How to apply it
- Step 1: Collect T and source-scoped constants P_a, H_v, M_m, R, and T_v.
- Step 2: Evaluate the exponential recoil-pressure expression exactly as written.
- Step 3: Apply the resulting recoil-pressure term on melt-pool surface SPH particles.

## 10. Assumptions
- The term acts on SPH particles located on the melt-pool surface.
- The recoil pressure is induced by evaporation occurring at the melt-pool surface.

## 11. Initial and boundary conditions
- Initial conditions: `UNKNOWN`
- Boundary conditions: `UNKNOWN`

## 12. Applicable materials and regimes
- Material context: Inconel 718 test case context on page 3
- Regime context: Source-scoped context involving metal evaporation
- Regime context: Source-scoped context involving recoil pressure

## 13. Validity conditions
- Validity-range status: `UNKNOWN`

## 14. Invalidity and failure conditions
- UNKNOWN

## 15. Numerical and implementation considerations
- No explicit units are stated on the cited source page; preserve source-scoped usage only.

## 16. Evidence table with paper/page/section/chunk/evidence IDs
- `paper_03` p.3 sec `paper_03_section_model` chunk `paper_03_p003_displayed_equation_2b62e107e5` ev `None`: The recoil pressure induced by the evaporation process occurring at the surface of a melt pool is the main mechanism of keyhole generation during laser-metal processing.
- `paper_03` p.3 sec `paper_03_section_model` chunk `paper_03_p003_displayed_equation_2b62e107e5` ev `None`: where Pa is the ambient pressure, Hv the enthalpy of evaporation, Mm the molar weight, R the molar gas constant, and Tv the boiling temperature.
- `paper_03` p.3 sec `paper_03_section_model` chunk `paper_03_p003_displayed_equation_2b62e107e5` ev `None`: This term acts on the SPH particle located on the melt pool surface.
- `paper_03` p.3 sec `paper_03_section_model` chunk `paper_03_p003_displayed_equation_2b62e107e5` ev `None`: This term acts on the SPH particle located on the melt pool surface.

## 17. Direct versus inferred field table
- `applicable_materials` -> `DIRECT`: The test case studied here pertains to a single-track laser powder bed fusion of Inconel 718.
- `assumptions` -> `DIRECT`: This term acts on the SPH particle located on the melt pool surface.
- `implementation_procedure` -> `INFERRED`: The paper states where the term acts and names the required constants; the ordered application steps are assembled conservatively from those statements.
- `physical_meaning` -> `PARAPHRASED`: The recoil pressure induced by the evaporation process occurring at the surface of a melt pool is the main mechanism of keyhole generation during laser-metal processing.
- `purpose` -> `PARAPHRASED`: The recoil pressure induced by the evaporation process occurring at the surface of a melt pool is the main mechanism of keyhole generation during laser-metal processing.
- `variables` -> `DIRECT`: where Pa is the ambient pressure, Hv the enthalpy of evaporation, Mm the molar weight, R the molar gas constant, and Tv the boiling temperature.

## 18. Remaining blocking gaps
- units
- validity_ranges
- invalidity_conditions
- boundary_conditions
- initial_conditions

## 19. Reviewer checklist
- Confirm all DIRECT and PARAPHRASED fields are backed by the cited source text.
- Confirm INFERRED fields are acceptable for human review but not treated as authoritative.
- Confirm no units, ranges, or applicability claims were invented.
- Confirm the repaired record should remain non-authoritative until explicit human approval.

## 20. Available human decisions
- `APPROVE_FOR_PROMOTION`
- `APPROVE_WITH_LIMITATIONS`
- `REQUEST_REVISION`
- `HOLD_FOR_MORE_EVIDENCE`
- `REJECT_AS_ENGINEERING_MODEL`
- `OUT_OF_SCOPE`