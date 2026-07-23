import unittest

from src.engineering_graph_retrieval.indexing import build_engineering_retrieval_index
from src.engineering_graph_retrieval.lexical_retrieval import build_lexical_index, score_lexical_relevance

from tests.engineering_graph_retrieval.helpers import build_temp_synthetic_graph


class LexicalRetrievalTests(unittest.TestCase):
    def test_target_quantity_score_signal(self):
        root = build_temp_synthetic_graph()
        index = build_engineering_retrieval_index(output_root=root, data_mode="SYNTHETIC")
        lexical = build_lexical_index(index)
        scores = score_lexical_relevance("pressure equation", lexical)
        self.assertTrue(any(field_scores for field_scores in scores.values()))
