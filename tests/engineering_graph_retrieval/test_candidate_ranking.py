import unittest

from src.engineering_graph_retrieval.candidate_ranking import rank_engineering_candidates
from src.engineering_graph_retrieval.indexing import build_engineering_retrieval_index
from src.engineering_graph_retrieval.query_understanding import parse_engineering_query

from tests.engineering_graph_retrieval.helpers import build_temp_synthetic_graph


class CandidateRankingTests(unittest.TestCase):
    def test_deterministic_ranking(self):
        root = build_temp_synthetic_graph()
        index = build_engineering_retrieval_index(output_root=root, data_mode="SYNTHETIC")
        query = parse_engineering_query("Find a pressure equation for SYNTHETIC_ALLOY_A.")
        left = rank_engineering_candidates(query, index)
        right = rank_engineering_candidates(query, index)
        self.assertEqual([item.candidate_node_id for item in left], [item.candidate_node_id for item in right])

    def test_score_explanation_completeness(self):
        root = build_temp_synthetic_graph()
        index = build_engineering_retrieval_index(output_root=root, data_mode="SYNTHETIC")
        query = parse_engineering_query("Find a pressure equation for SYNTHETIC_ALLOY_A.")
        ranked = rank_engineering_candidates(query, index)
        self.assertTrue(ranked[0].ranking_explanation)
