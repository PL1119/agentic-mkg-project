"""Constants for governed engineering graph retrieval."""

from __future__ import annotations

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_ROOT = PROJECT_ROOT / "outputs" / "engineering_graph_retrieval"
SCHEMA_ROOT = PROJECT_ROOT / "schemas" / "engineering_graph_retrieval"

QUERY_SCHEMA_VERSION = "phase3b1.engineering_query.v1"
SUPPORT_BUNDLE_SCHEMA_VERSION = "phase3b1.support_bundle.v1"
RETRIEVAL_RESULT_SCHEMA_VERSION = "phase3b1.retrieval_result.v1"
RETRIEVAL_CANDIDATE_SCHEMA_VERSION = "phase3b1.retrieval_candidate.v1"
COMPARISON_RESULT_SCHEMA_VERSION = "phase3b1.comparison_result.v1"

RETRIEVAL_ACTOR = "phase3b1_engineering_graph_retrieval"

MODE_ENGINEERING_LEXICAL = "ENGINEERING_LEXICAL"
MODE_ENGINEERING_GRAPH = "ENGINEERING_GRAPH"
MODE_ENGINEERING_HYBRID_RULED = "ENGINEERING_HYBRID_RULED"
DEFAULT_RETRIEVAL_MODE = MODE_ENGINEERING_HYBRID_RULED

DATA_MODE_REAL = "REAL"
DATA_MODE_SYNTHETIC = "SYNTHETIC"

SUPPORTED_RELATIONS = [
    "HAS_OUTPUT",
    "HAS_INPUT",
    "APPLIES_TO_MATERIAL",
    "REQUIRES_CONDITION",
    "INVALID_WHEN",
    "HAS_PROCEDURE",
    "VERIFIED_BY",
    "DERIVED_FROM",
    "LOCATED_IN",
    "ALTERNATIVE_TO",
]

RELATION_PRIORITY = {
    "HAS_OUTPUT": 0,
    "HAS_INPUT": 1,
    "APPLIES_TO_MATERIAL": 2,
    "REQUIRES_CONDITION": 3,
    "INVALID_WHEN": 4,
    "HAS_PROCEDURE": 5,
    "VERIFIED_BY": 6,
    "DERIVED_FROM": 7,
    "LOCATED_IN": 8,
    "ALTERNATIVE_TO": 9,
}

LEXICAL_FIELD_WEIGHTS = {
    "name": 1.0,
    "equation": 0.8,
    "purpose": 1.0,
    "physical_meaning": 0.8,
    "target_quantities": 1.0,
    "inputs": 0.7,
    "outputs": 0.9,
    "materials": 0.7,
    "regimes": 0.5,
    "conditions": 0.6,
    "implementation": 0.5,
    "verification": 0.4,
    "evidence": 0.4,
    "source": 0.2,
}

COMPONENT_WEIGHTS = {
    "lexical_relevance": 0.28,
    "target_quantity_match": 0.16,
    "input_output_match": 0.12,
    "material_applicability_match": 0.12,
    "regime_match": 0.08,
    "operating_condition_match": 0.06,
    "implementation_availability": 0.05,
    "evidence_completeness": 0.05,
    "verification_quality": 0.04,
    "governance_eligibility": 0.02,
    "provenance_completeness": 0.02,
}

DEFAULT_MAX_CANDIDATES = 5
DEFAULT_MAX_SUPPORT_NODES = 18
DEFAULT_SUPPORT_DEPTH = 2

REAL_RUN_LABEL = "real_mode"
SYNTHETIC_RUN_LABEL = "synthetic_mode"
