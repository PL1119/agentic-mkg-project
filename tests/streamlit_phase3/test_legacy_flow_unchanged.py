import unittest
from unittest.mock import patch

from app.streamlit_app import run_search


class LegacyFlowUnchangedTests(unittest.TestCase):
    @patch("app.streamlit_app.write_retrieval_outputs")
    @patch("app.streamlit_app.resolve_output_paths")
    @patch("app.streamlit_app.generate_and_write_grounded_answer")
    @patch("app.streamlit_app.retrieve_graph_matches")
    def test_legacy_run_search_uses_only_legacy_path(self, retrieve_graph_matches, generate_and_write_grounded_answer, resolve_output_paths, write_retrieval_outputs):
        retrieve_graph_matches.return_value = {"query": "legacy", "matches": [], "subgraph": {"nodes": [], "edges": []}}
        generate_and_write_grounded_answer.return_value = ({"answer_status": "grounded"}, "outputs/answers/test.json")
        resolve_output_paths.return_value = ("outputs/retrieval/test.json", "outputs/retrieval/test.html")

        result, answer, json_path, html_path, answer_path = run_search("legacy", 5)

        retrieve_graph_matches.assert_called_once_with("legacy", top_k=5)
        generate_and_write_grounded_answer.assert_called_once_with(retrieve_graph_matches.return_value)
        write_retrieval_outputs.assert_called_once()
        self.assertEqual("outputs/retrieval/test.json", json_path)
        self.assertEqual("outputs/retrieval/test.html", html_path)
        self.assertEqual("outputs/answers/test.json", answer_path)
        self.assertEqual({"query": "legacy", "matches": [], "subgraph": {"nodes": [], "edges": []}}, result)
        self.assertEqual({"answer_status": "grounded"}, answer)
