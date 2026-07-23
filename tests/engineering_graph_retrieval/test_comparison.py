import hashlib
import unittest
from pathlib import Path

from src.engineering_graph_retrieval.comparison import compare_with_legacy_retrieval
from src.engineering_graph_retrieval.query_understanding import parse_engineering_query
from src.engineering_graph_retrieval.retrieval import retrieve_engineering_knowledge

from tests.engineering_graph_retrieval.helpers import build_temp_synthetic_graph


class ComparisonTests(unittest.TestCase):
    def test_legacy_comparison_does_not_mutate_legacy_retrieval(self):
        target = Path("outputs/retrieval/how_is_recoil_pressure_modeled_top5.json")
        before = hashlib.sha256(target.read_bytes()).hexdigest()
        root = build_temp_synthetic_graph()
        query = parse_engineering_query("Find a pressure equation for SYNTHETIC_ALLOY_A.")
        result = retrieve_engineering_knowledge(query.natural_language_query, output_root=root, data_mode="SYNTHETIC")
        _ = compare_with_legacy_retrieval(query, result)
        after = hashlib.sha256(target.read_bytes()).hexdigest()
        self.assertEqual(before, after)

    def test_alternative_model_comparison_contract(self):
        root = build_temp_synthetic_graph()
        query = parse_engineering_query("Compare the available pressure and heat source models.")
        result = retrieve_engineering_knowledge(query.natural_language_query, output_root=root, data_mode="SYNTHETIC")
        comparison = compare_with_legacy_retrieval(query, result)
        self.assertIn("eligible_candidate_count", comparison.comparison_metrics)
