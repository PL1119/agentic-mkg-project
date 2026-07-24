# SYNTHETIC EVALUATION ONLY

# Engineering Implementation Proposal

## Recommendation state
SYNTHETIC_EVALUATION_ONLY

## Intent
prediction

## Selected model
Gaussian laser heat source

## Governing relation
q=2AP/(\pi R^2)\exp(-2r^2/R^2)

## Missing required inputs
- synthetic input temperature

## Ordered implementation steps
- Step 1: Collect the source-scoped inputs and parameters needed to evaluate Gaussian laser heat source.
- Step 2: Evaluate the equation or model exactly as written in the source packet and preserve the cited provenance with the computed result.
- Step 3: Arrange the exact supported governing relation without altering its form: q=2AP/(\pi R^2)\exp(-2r^2/R^2)
- Step 4: Obtain or justify every missing required input before attempting a calculation or simulation run.
- Step 5: Perform validation checks against supported applicability, warnings, and invalidity conditions before trusting any result.

## Warnings
- No compatible structured validity range is documented.
- Synthetic evaluation mode is active. Results are not production knowledge.

## Questions for the user
- Can you supply or justify the value for synthetic input temperature?