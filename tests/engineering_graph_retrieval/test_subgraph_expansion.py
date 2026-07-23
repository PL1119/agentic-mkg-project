import unittest

from src.engineering_graph_retrieval.indexing import build_engineering_retrieval_index
from src.engineering_graph_retrieval.subgraph_expansion import assemble_support_subgraph
from src.engineering_knowledge_graph.serialization import load_graph_snapshot

from tests.engineering_graph_retrieval.helpers import build_temp_synthetic_graph


class SubgraphExpansionTests(unittest.TestCase):
    def test_bounded_cycle_safe_expansion(self):
        root = build_temp_synthetic_graph()
        snapshot = load_graph_snapshot(root / "current" / "snapshot.json")
        index = build_engineering_retrieval_index(output_root=root, data_mode="SYNTHETIC")
        nodes, edges = assemble_support_subgraph(snapshot, index.candidates[0].candidate_node_id, max_nodes=8, max_depth=2)
        self.assertLessEqual(len(nodes), 8)
        self.assertTrue(edges)

    def test_relation_aware_expansion(self):
        root = build_temp_synthetic_graph()
        snapshot = load_graph_snapshot(root / "current" / "snapshot.json")
        index = build_engineering_retrieval_index(output_root=root, data_mode="SYNTHETIC")
        _, edges = assemble_support_subgraph(snapshot, index.candidates[0].candidate_node_id, max_nodes=12, max_depth=2)
        relations = {edge["relation"] for edge in edges}
        self.assertIn("HAS_OUTPUT", relations)
