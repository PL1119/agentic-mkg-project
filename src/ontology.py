ENTITY_TYPES = [
    "Paper",
    "Page",
    "Section",
    "Equation",
    "Model",
    "Variable",
    "ProcessParameter",
    "MaterialProperty",
    "BoundaryCondition",
    "Assumption",
    "Phenomenon",
    "PhysicalLaw",
    "PerformanceMetric",
    "Application",
    "Evidence",
]

RELATION_TYPES = [
    "contains_page",
    "contains_section",
    "contains_equation",
    "has_input",
    "has_output",
    "defines",
    "predicts",
    "uses_model",
    "requires_assumption",
    "has_boundary_condition",
    "influences",
    "influences_positive",
    "influences_negative",
    "valid_in_regime",
    "supported_by",
    "similar_to",
    "shares_variable",
    "shares_output",
    "models_same_phenomenon",
    "similar_assumption",
    "related_to",
]

TREE_GROUPS = {
    "inputs": ["Variable", "ProcessParameter", "MaterialProperty"],
    "outputs": ["PerformanceMetric"],
    "assumptions": ["Assumption", "BoundaryCondition"],
    "physics": ["Phenomenon", "PhysicalLaw"],
    "applications": ["Application"],
    "evidence": ["Evidence"],
}


def ontology_prompt_text() -> str:
    return f"""
Allowed entity types:
{ENTITY_TYPES}

Allowed relation types:
{RELATION_TYPES}

Use these exact types and relations only.
""".strip()


def valid_entity_type(t: str) -> bool:
    return t in ENTITY_TYPES


def valid_relation_type(r: str) -> bool:
    return r in RELATION_TYPES
