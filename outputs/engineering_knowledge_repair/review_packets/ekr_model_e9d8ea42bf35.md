# Evidence Repair Review: Porosity response surface

## 1. Candidate identity
- Candidate record ID: `ekr_model_e9d8ea42bf35`
- Source proposal ID: `proposal_309b0cafcad4`
- Source verification result ID: `ver_566e1caf4972`
- Source controller decision ID: `controller_decision_53c689eda550`
- Review-only promotion packet: `outputs/engineering_knowledge_promotion/review_packets/proposal_309b0cafcad4.json`

## 2. Equation/model
P=aX_1+bX_2+cX_3+dX_1^2+eX_2^2+fX_3^2+gX_1X_2+hX_1X_3+iX_2X_3+j

## 3. Scientific purpose
Estimate porosity from coded LPBF process parameters within the paper's response-surface design.

## 4. Why it matters
Represents a second-order empirical response surface for process-parameter influence on porosity.

## 5. Required inputs
- X_1: Coded scanning speed.
- X_2: Coded laser power.
- X_3: Coded hatch distance.
- P: Predicted LPBF porosity.

## 6. Produced outputs
- Porosity response surface: UNKNOWN

## 7. Variables and parameters
- X_1: Coded scanning speed.; unit=UNKNOWN
- X_2: Coded laser power.; unit=UNKNOWN
- X_3: Coded hatch distance.; unit=UNKNOWN
- P: Predicted LPBF porosity.; unit=UNKNOWN

## 8. Units
- Units readiness: `UNKNOWN`

## 9. How to apply it
- Step 1: Map physical process settings to the coded variables X1, X2, and X3 using the source experiment design.
- Step 2: Evaluate the second-order polynomial with the fitted coefficients.
- Step 3: Treat the result as a source-scoped interpolation aid for low-porosity optimization, not a general extrapolation model.

## 10. Assumptions
- Second-order polynomial response surface.
- Coefficients are fitted by ordinary least squares.

## 11. Initial and boundary conditions
- Initial conditions: `UNKNOWN`
- Boundary conditions: `UNKNOWN`

## 12. Applicable materials and regimes
- Material context: commercially pure titanium grade 1 powder
- Regime context: small cubical LPBF samples
- Regime context: process-window optimization for low porosity

## 13. Validity conditions
- Validity-range status: `UNKNOWN`

## 14. Invalidity and failure conditions
- The paper reports that the response surface does not fully describe very high porosity and requires further validation for larger or more complex parts.

## 15. Numerical and implementation considerations

## 16. Evidence table with paper/page/section/chunk/evidence IDs
- `paper_05` p.1 sec `paper_05_section_optimization` chunk `None` ev `None`: a design of experiments is used in order to establish a process window on laser power, hatch distance, and scanning speed to minimize volume porosity in the as-printed state.
- `paper_05` p.1 sec `paper_05_section_optimization` chunk `None` ev `None`: A second-order polynomial function was used to describe the influence of three process parameters on porosity.
- `paper_05` p.1 sec `paper_05_section_optimization` chunk `None` ev `None`: X1, X2, and X3 are scanning speed, laser power, and hatch distance; coefficients are fitted by ordinary least squares.
- `paper_05` p.1 sec `paper_05_section_optimization` chunk `None` ev `None`: The paper reports that the response surface does not completely describe very high porosity and is validated mainly for small specimens.
- `paper_05` p.1 sec `paper_05_section_optimization` chunk `None` ev `None`: X1, X2, and X3 are scanning speed, laser power, and hatch distance; coefficients are fitted by ordinary least squares.

## 17. Direct versus inferred field table
- `applicable_materials` -> `DIRECT`: LPBF printing of CP titanium grade 1 powder
- `applicable_regimes` -> `PARAPHRASED`: validated mainly for small cubical samples
- `implementation_procedure` -> `INFERRED`: The paper states the coded-variable assignments and OLS basis; the ordered procedure only expresses the necessary execution order.
- `invalidity_conditions` -> `PARAPHRASED`: The paper reports that the response surface does not completely describe very high porosity and is validated mainly for small specimens.
- `physical_meaning` -> `DIRECT`: A second-order polynomial function was used to describe the influence of three process parameters on porosity.
- `purpose` -> `PARAPHRASED`: a design of experiments is used in order to establish a process window on laser power, hatch distance, and scanning speed to minimize volume porosity in the as-printed state.
- `variables` -> `DIRECT`: X1, X2, and X3 are scanning speed, laser power, and hatch distance; coefficients are fitted by ordinary least squares.

## 18. Remaining blocking gaps
- physical parameter ranges
- units for coded variables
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