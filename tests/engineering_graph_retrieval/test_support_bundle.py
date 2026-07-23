import unittest

from src.engineering_graph_retrieval.candidate_ranking import rank_engineering_candidates
from src.engineering_graph_retrieval.indexing import build_engineering_retrieval_index
from src.engineering_graph_retrieval.query_understanding import parse_engineering_query
from src.engineering_graph_retrieval.support_bundle import assemble_engineering_support_bundle
from src.engineering_knowledge_graph.serialization import load_graph_snapshot

from tests.engineering_graph_retrieval.helpers import build_temp_synthetic_graph


class SupportBundleTests(unittest.TestCase):
    def test_support_bundle_schema_fields(self):
        root = build_temp_synthetic_graph()
        snapshot = load_graph_snapshot(root / "current" / "snapshot.json")
        index = build_engineering_retrieval_index(output_root=root, data_mode="SYNTHETIC")
        query = parse_engineering_query("Find a pressure equation for SYNTHETIC_ALLOY_A.")
        candidate = rank_engineering_candidates(query, index)[0]
        bundle = assemble_engineering_support_bundle(query, candidate, index.candidates[0], snapshot)
        self.assertTrue(bundle.evidence)
        self.assertTrue(bundle.traceability["node_traceability"])

    def test_missing_input_detection(self):
        root = build_temp_synthetic_graph()
        snapshot = load_graph_snapshot(root / "current" / "snapshot.json")
        index = build_engineering_retrieval_index(output_root=root, data_mode="SYNTHETIC")
        query = parse_engineering_query("Identify missing inputs for the recoil pressure model.")
        candidate = rank_engineering_candidates(query, index)[0]
        bundle = assemble_engineering_support_bundle(query, candidate, index.candidates[0], snapshot)
        self.assertIsInstance(bundle.required_inputs, list)
