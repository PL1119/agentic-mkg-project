import unittest

from src.engineering_graph_retrieval.indexing import build_engineering_retrieval_index
from src.engineering_graph_retrieval.traceability import build_bundle_traceability
from src.engineering_knowledge_graph.serialization import load_graph_snapshot

from tests.engineering_graph_retrieval.helpers import build_temp_synthetic_graph


class TraceabilityTests(unittest.TestCase):
    def test_traceability_preserved(self):
        root = build_temp_synthetic_graph()
        snapshot = load_graph_snapshot(root / "current" / "snapshot.json")
        index = build_engineering_retrieval_index(output_root=root, data_mode="SYNTHETIC")
        traceability = build_bundle_traceability(snapshot, index.candidates[0].graph_node_ids, index.candidates[0].graph_edge_ids)
        self.assertTrue(traceability["node_traceability"])
