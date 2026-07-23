import unittest

from src.engineering_graph_retrieval.result_models import generate_bundle_id, generate_comparison_id, generate_result_id


class ResultModelTests(unittest.TestCase):
    def test_result_id_generation(self):
        self.assertEqual(
            generate_result_id("q1", "ENGINEERING_HYBRID_RULED", "v1"),
            generate_result_id("q1", "ENGINEERING_HYBRID_RULED", "v1"),
        )

    def test_bundle_id_generation(self):
        self.assertTrue(generate_bundle_id("q1", "node1").startswith("engr_bundle_"))

    def test_comparison_id_generation(self):
        self.assertTrue(generate_comparison_id("q1", "ENGINEERING_HYBRID_RULED", None).startswith("engr_compare_"))
