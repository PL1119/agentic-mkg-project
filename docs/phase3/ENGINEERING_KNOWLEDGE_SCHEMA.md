# Engineering Knowledge Schema

This schema is intentionally minimal. It is designed to satisfy the PI's "what, how, why, and when" requirement without overdesigning the first implementation.

## 1. Minimal Core Node Types

### Paper

- Meaning: source scientific document.
- Required attributes: `paper_id`, `title`, `source_path`.
- Optional attributes: `authors`, `year`, `doi`.
- Identity rule: stable repository paper ID.
- Category: evidence container.

### Section

- Meaning: named section within a paper.
- Required attributes: `section_id`, `paper_id`, `name`.
- Optional attributes: `page_span`.
- Identity rule: `(paper_id, section_id)`.
- Category: evidence container.

### Evidence

- Meaning: sourced textual or image-grounded evidence fragment.
- Required attributes: `evidence_id`, `paper_id`, `page`, `text`.
- Optional attributes: `section_id`, `chunk_id`, `image_path`, `source_kind`.
- Identity rule: stable hash of source location plus normalized text.
- Category: evidence.

### EquationModel

- Meaning: an equation, constitutive law, model, algorithmic update rule, or implementation-relevant mathematical relation.
- Required attributes:
  - `record_id`
  - `name`
  - `kind`
  - `original_text`
  - `purpose`
  - `target_quantity`
- Optional attributes:
  - `normalized_text`
  - `model_family`
  - `physical_meaning`
  - `implementation_steps`
  - `numerical_concerns`
- Identity rule:
  - stable local ID on first extraction
  - later optional canonical linking through alias table
- Category: scientific fact candidate plus procedure anchor.

### Quantity

- Meaning: variable, parameter, output quantity, material property, or state quantity.
- Required attributes: `quantity_id`, `name`, `role`.
- Optional attributes: `symbol`, `description`, `unit`, `dimensionality`.
- Identity rule: canonical normalized scientific name plus role within a namespace.
- Category: scientific fact/procedure support.

### Condition

- Meaning: assumption, initial condition, boundary condition, validity condition, invalidity condition, operating regime statement.
- Required attributes: `condition_id`, `condition_type`, `text`.
- Optional attributes: `structured_range`, `unit`, `severity`.
- Identity rule: normalized statement plus type.
- Category: applicability fact.

### Material

- Meaning: material class, composition, or material system.
- Required attributes: `material_id`, `name`.
- Optional attributes: `class`, `composition`, `aliases`.
- Identity rule: canonical material label or curated synonym map.
- Category: applicability fact.

### ImplementationProcedure

- Meaning: procedural instructions for applying an equation/model.
- Required attributes: `procedure_id`, `summary`.
- Optional attributes: `steps`, `required_inputs`, `expected_outputs`, `code_refs`.
- Identity rule: hash of normalized step sequence within parent equation/model.
- Category: procedure.

### VerificationResult

- Meaning: explicit verification judgment on an extracted equation/model/procedure.
- Required attributes:
  - `verification_id`
  - `subject_id`
  - `status`
  - `verifier_role`
  - `rationale`
- Optional attributes:
  - `checks`
  - `limitations`
  - `confidence`
- Identity rule: unique per subject and verification run.
- Category: verification.

### UpdateProposal

- Meaning: auditable proposed graph change.
- Required attributes:
  - `proposal_id`
  - `subject_ids`
  - `proposed_by`
  - `change_type`
  - `status`
- Optional attributes:
  - `duplicate_of`
  - `conflicts_with`
  - `review_notes`
- Identity rule: stable proposal UUID.
- Category: workflow/governance.

## 2. Optional Extended Node Types

- `UserRequest`
- `ResearchTask`
- `CodeArtifact`
- `Dataset`
- `Claim`
- `Unit`

These are useful later, but they are not necessary for the smallest safe first prototype.

## 3. Minimal Edge Vocabulary

### `DERIVED_FROM`

- Source: `EquationModel`, `Condition`, `Quantity`, `ImplementationProcedure`
- Target: `Evidence`
- Direction: source -> evidence
- Semantics: this knowledge record is grounded in this evidence.
- Provenance requirement: yes
- Directly extractable: yes
- Inferable: no
- Verification required: no for existence, yes for authoritative acceptance

### `LOCATED_IN`

- Source: `Evidence`, `Section`
- Target: `Paper`
- Direction: source -> target
- Semantics: containment/source location.
- Provenance requirement: yes
- Directly extractable: yes
- Inferable: no
- Verification required: no

### `HAS_INPUT`

- Source: `EquationModel`
- Target: `Quantity`
- Direction: source -> target
- Semantics: required input quantity.
- Provenance requirement: yes
- Directly extractable: yes
- Inferable: yes
- Verification required: yes before authoritative acceptance

### `HAS_OUTPUT`

- Source: `EquationModel`
- Target: `Quantity`
- Direction: source -> target
- Semantics: computed/predicted output quantity.
- Provenance requirement: yes
- Directly extractable: yes
- Inferable: yes
- Verification required: yes

### `APPLIES_TO_MATERIAL`

- Source: `EquationModel`
- Target: `Material`
- Direction: source -> target
- Semantics: applicable material or material class.
- Provenance requirement: yes
- Directly extractable: yes
- Inferable: cautiously
- Verification required: yes

### `REQUIRES_CONDITION`

- Source: `EquationModel`, `ImplementationProcedure`
- Target: `Condition`
- Direction: source -> target
- Semantics: necessary assumption, initial condition, boundary condition, or validity regime.
- Provenance requirement: yes
- Directly extractable: yes
- Inferable: yes
- Verification required: yes

### `INVALID_WHEN`

- Source: `EquationModel`
- Target: `Condition`
- Direction: source -> target
- Semantics: known unsupported or failed regime.
- Provenance requirement: yes
- Directly extractable: yes
- Inferable: cautiously
- Verification required: yes

### `HAS_PROCEDURE`

- Source: `EquationModel`
- Target: `ImplementationProcedure`
- Direction: source -> target
- Semantics: procedure for applying or implementing the model.
- Provenance requirement: yes
- Directly extractable: partially
- Inferable: yes
- Verification required: yes

### `VERIFIED_BY`

- Source: `EquationModel`, `ImplementationProcedure`, `UpdateProposal`
- Target: `VerificationResult`
- Direction: source -> target
- Semantics: verification record attached to the subject.
- Provenance requirement: yes
- Directly extractable: no
- Inferable: no
- Verification required: this edge is the verification record itself

### `ALTERNATIVE_TO`

- Source: `EquationModel`
- Target: `EquationModel`
- Direction: bidirectional conceptual pair, stored as directed edge
- Semantics: competing or substitute model for similar task/output.
- Provenance requirement: yes
- Directly extractable: sometimes
- Inferable: yes
- Verification required: yes

### `PROPOSES_UPDATE`

- Source: `Builder`, `Implementer`, `Verifier` role record or actor reference
- Target: `UpdateProposal`
- Direction: source -> target
- Semantics: who proposed a change.
- Provenance requirement: yes
- Directly extractable: workflow-generated
- Inferable: no
- Verification required: no

## 4. Example Equation Knowledge Record

```json
{
  "record_id": "eqm::paper_03_eq_002",
  "original_equation_text": "\\hat{p}(T)=0.54P_a\\exp[-H_vM_m/R(1/T-1/T_v)]",
  "normalized_equation_text": "p_hat(T)=0.54*P_a*exp((-H_v*M_m/R)*(1/T-1/T_v))",
  "equation_name": "Temperature-dependent recoil pressure",
  "model_family": "evaporation recoil pressure relation",
  "kind": "Equation",
  "purpose": "Estimate recoil pressure from surface temperature and boiling-related parameters.",
  "physical_meaning": "Represents vapor-induced pressure acting on the melt surface during evaporation.",
  "target_quantity": "recoil pressure",
  "inputs": [
    {
      "quantity_id": "qty::surface_temperature",
      "name": "surface temperature",
      "symbol": "T",
      "role": "input",
      "unit": "K"
    },
    {
      "quantity_id": "qty::boiling_temperature",
      "name": "boiling temperature",
      "symbol": "T_v",
      "role": "input",
      "unit": "K"
    }
  ],
  "outputs": [
    {
      "quantity_id": "qty::recoil_pressure",
      "name": "recoil pressure",
      "role": "output",
      "unit": "Pa"
    }
  ],
  "variables": [
    {
      "quantity_id": "qty::surface_temperature",
      "name": "surface temperature",
      "symbol": "T",
      "role": "state_variable",
      "unit": "K"
    }
  ],
  "parameters": [
    {
      "quantity_id": "qty::ambient_pressure",
      "name": "ambient pressure",
      "symbol": "P_a",
      "role": "parameter",
      "unit": "Pa"
    }
  ],
  "units": {
    "target_quantity_unit": "Pa",
    "input_units": {
      "surface temperature": "K",
      "boiling temperature": "K"
    }
  },
  "assumptions": [
    "evaporation-driven recoil regime is active"
  ],
  "initial_conditions": [],
  "boundary_conditions": [
    "applies at the melt-pool free surface"
  ],
  "material_applicability": [
    {
      "material_id": "mat::metal_melt",
      "name": "metal melt",
      "scope": "generic"
    }
  ],
  "physical_regime_applicability": [
    "laser-induced surface evaporation",
    "free-surface melt-pool dynamics"
  ],
  "validity_ranges": [],
  "invalidity_conditions": [
    "unsupported when evaporation is absent",
    "unsupported when required thermophysical parameters are unavailable"
  ],
  "calibration_needs": [
    "confirm parameter definitions and material constants from source paper or supporting references"
  ],
  "implementation_steps": [
    "Collect required thermodynamic parameters and surface temperature.",
    "Verify that the modeled regime includes active evaporation.",
    "Evaluate the exponential recoil-pressure expression with consistent SI units.",
    "Propagate the resulting pressure into the governing momentum or free-surface model."
  ],
  "numerical_concerns": [
    "exponential sensitivity may cause overflow or strong stiffness at extreme temperatures"
  ],
  "alternatives": [
    "empirical recoil-pressure closures",
    "coupled vapor-flow boundary models"
  ],
  "evidence": [
    {
      "evidence_id": "ev::paper_03::page_3::recoil_pressure_1",
      "paper_id": "paper_03",
      "page": 3,
      "section_id": "paper_03_section_model",
      "text": "The recoil pressure term is an exponential function of temperature and acts on melt-pool surface particles."
    }
  ],
  "provenance": {
    "paper_id": "paper_03",
    "section_id": "paper_03_section_model",
    "page": 3,
    "source_artifact": "outputs/codex_synthesized/synthesized_mkg.json",
    "source_equation_id": "paper_03_eq_002"
  },
  "extraction_status": "proposed",
  "verification_status": "verified_with_limitations",
  "evidence_strength": 0.78
}
```

## 5. Knowledge Lifecycle

States:

- `extracted`
- `proposed`
- `under_review`
- `verified`
- `verified_with_limitations`
- `contested`
- `rejected`
- `deprecated`

### Allowed transitions

- `extracted -> proposed`
- `proposed -> under_review`
- `under_review -> verified`
- `under_review -> verified_with_limitations`
- `under_review -> rejected`
- `verified -> contested`
- `verified_with_limitations -> contested`
- `verified -> deprecated`
- `verified_with_limitations -> deprecated`
- `contested -> under_review`
- `contested -> rejected`
- `contested -> verified_with_limitations`

### Evidence requirements

- `extracted -> proposed`:
  - at least one source evidence record
  - provenance to paper/page

- `proposed -> under_review`:
  - complete schema record
  - duplicate/conflict check completed

- `under_review -> verified`:
  - source grounding present
  - applicability checked
  - no critical unresolved contradictions

- `under_review -> verified_with_limitations`:
  - same as above, but with explicit limitations or missing confirmations

- `under_review -> rejected`:
  - unsupported or contradicted

- `verified -> contested`:
  - new contradictory evidence or failed implementation/verifier result

### Who may propose transitions

- Builder:
  - `extracted -> proposed`
- Implementer:
  - may create proposal records and contest records, but not directly verify authoritative graph facts
- Verifier:
  - may recommend `verified`, `verified_with_limitations`, `rejected`, or `contested`
- Graph Update Controller:
  - authorizes state changes into authoritative graph state

### Conflict coexistence

- Conflicting claims must coexist as separate records with:
  - different `record_id`
  - shared canonical topic links if applicable
  - explicit `contested` or `alternative` relations
- The system should never silently overwrite one claim with another.

### Historical version preservation

- Every accepted or rejected proposal receives:
  - immutable proposal record
  - timestamp
  - proposer identity
  - reviewer/controller decision
  - prior version reference
