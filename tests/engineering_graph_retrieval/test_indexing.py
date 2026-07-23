import unittest

from src.engineering_graph_retrieval.indexing import build_engineering_retrieval_index

from tests.engineering_graph_retrieval.helpers import build_temp_synthetic_graph


class IndexingTests(unittest.TestCase):
    def test_real_empty_graph_index(self):
        index = build_engineering_retrieval_index(output_root=None)
        self.assertEqual(0, len(index.candidates))

    def test_lexical_indexing_preserves_field_structure(self):
        root = build_temp_synthetic_graph()
        index = build_engineering_retrieval_index(output_root=root, data_mode="SYNTHETIC")
        self.assertGreaterEqual(len(index.candidates), 1)
        candidate = index.candidates[0]
        self.assertIn("target_quantities", candidate.field_texts)
        self.assertIn("materials", candidate.field_texts)
