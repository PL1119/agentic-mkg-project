import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_graph.node_models import GraphNode, NodeType, generate_graph_node_id


class GraphNodeModelTests(unittest.TestCase):
    def test_deterministic_graph_node_id(self):
        node_id_1 = generate_graph_node_id(node_type=NodeType.EQUATION_MODEL, identity_parts=["ekr_model_x"])
        node_id_2 = generate_graph_node_id(node_type=NodeType.EQUATION_MODEL, identity_parts=["ekr_model_x"])
        self.assertEqual(node_id_1, node_id_2)

    def test_node_json_round_trip(self):
        node = GraphNode(
            node_id=generate_graph_node_id(node_type=NodeType.PAPER, identity_parts=["paper_01"]),
            node_type=NodeType.PAPER,
            label="paper_01",
            attributes={"paper_id": "paper_01"},
            source_record_ids=["ekr_model_x"],
            evidence_ids=["ev_1"],
            provenance={"paper_id": "paper_01"},
            created_at="2026-07-23T00:00:00Z",
        )
        document = model_to_dict(node)
        round_trip = json.loads(json.dumps(document))
        self.assertEqual(document["node_id"], round_trip["node_id"])
        self.assertEqual("Paper", round_trip["node_type"])


if __name__ == "__main__":
    unittest.main()
