import tempfile
import unittest
from pathlib import Path

from src.engineering_graph_retrieval.retrieval import retrieve_engineering_knowledge
from src.engineering_graph_retrieval.serialization import explain_retrieval_result, load_retrieval_result, write_retrieval_json

from tests.engineering_graph_retrieval.helpers import build_temp_synthetic_graph


class SerializationTests(unittest.TestCase):
    def test_result_round_trip(self):
        root = build_temp_synthetic_graph()
        result = retrieve_engineering_knowledge("Find a pressure equation for SYNTHETIC_ALLOY_A.", output_root=root, data_mode="SYNTHETIC")
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "result.json"
            write_retrieval_json(result, path)
            loaded = load_retrieval_result(path)
            self.assertEqual(result.result_id, loaded["result_id"])

    def test_explanation_generation(self):
        root = build_temp_synthetic_graph()
        result = retrieve_engineering_knowledge("Find a pressure equation for SYNTHETIC_ALLOY_A.", output_root=root, data_mode="SYNTHETIC")
        text = explain_retrieval_result({"query": {"natural_language_query": "q"}, "eligible_candidate_count": result.eligible_candidate_count, "candidates": [{"candidate_name": result.candidates[0].candidate_name}] if result.candidates else []})
        self.assertTrue(text)
