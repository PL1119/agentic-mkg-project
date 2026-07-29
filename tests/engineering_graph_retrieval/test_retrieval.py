import unittest

from src.engineering_graph_retrieval.retrieval import retrieve_engineering_knowledge

from tests.engineering_graph_retrieval.helpers import build_temp_synthetic_graph, sha256_tree


class RetrievalTests(unittest.TestCase):
    def test_real_empty_graph_returns_honest_zero_result_response(self):
        result = retrieve_engineering_knowledge("Find a pressure equation for SYNTHETIC_ALLOY_A.", include_pending=True)
        self.assertEqual(0, result.eligible_candidate_count)
        self.assertTrue(any("No Controller-accepted engineering knowledge" in item for item in result.global_warnings))

    def test_real_pending_recoil_pressure_candidate_does_not_appear_as_approved_result(self):
        result = retrieve_engineering_knowledge("How is recoil pressure modeled?", include_pending=True)
        self.assertEqual(0, result.eligible_candidate_count)
        self.assertEqual([], list(result.support_bundles))
        self.assertTrue(any(item.get("source_record_id") == "ekr_eq_d7bc51d39e69" for item in result.pending_matches))

    def test_synthetic_records_excluded_from_real_mode(self):
        result = retrieve_engineering_knowledge("Find a pressure equation for SYNTHETIC_ALLOY_A.")
        self.assertEqual(0, result.eligible_candidate_count)

    def test_synthetic_retrieval_produces_candidates(self):
        root = build_temp_synthetic_graph()
        result = retrieve_engineering_knowledge("Find a pressure equation for SYNTHETIC_ALLOY_A.", output_root=root, data_mode="SYNTHETIC")
        self.assertGreaterEqual(result.eligible_candidate_count, 1)

    def test_retrieval_does_not_mutate_engineering_graph(self):
        root = build_temp_synthetic_graph()
        before = sha256_tree(root)
        _ = retrieve_engineering_knowledge("Find a pressure equation for SYNTHETIC_ALLOY_A.", output_root=root, data_mode="SYNTHETIC")
        after = sha256_tree(root)
        self.assertEqual(before, after)
