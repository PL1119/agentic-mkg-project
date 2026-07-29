import unittest

from src.engineering_graph_retrieval.indexing import EngineeringCandidateRecord, EngineeringRetrievalIndex, build_engineering_retrieval_index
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

    def test_empty_field_vocabulary_does_not_break_other_fields(self):
        index = EngineeringRetrievalIndex(
            graph_version="test",
            candidates=[
                EngineeringCandidateRecord(
                    candidate_node_id="n1",
                    candidate_record_id="r1",
                    candidate_name="Pressure model",
                    equation="p=T",
                    normalized_equation="p=T",
                    model_family="equation",
                    purpose="pressure model",
                    physical_meaning="pressure relation",
                    field_texts={
                        "name": "Pressure model",
                        "equation": "p T",
                        "purpose": "pressure model",
                        "physical_meaning": "pressure relation",
                        "target_quantities": "pressure",
                        "inputs": "temperature",
                        "outputs": "pressure",
                        "materials": "the and if",
                        "regimes": "",
                        "conditions": "",
                        "implementation": "",
                        "verification": "",
                        "evidence": "observed pressure relation",
                        "source": "paper 03",
                        "limitations": "",
                    },
                )
            ],
        )
        lexical = build_lexical_index(index)
        scores = score_lexical_relevance("pressure equation", lexical)
        self.assertIn("n1", scores)
        self.assertGreater(scores["n1"].get("name", 0.0), 0.0)
