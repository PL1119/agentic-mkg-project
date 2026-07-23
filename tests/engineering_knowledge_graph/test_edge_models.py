import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_graph.edge_models import GraphEdge, RelationType, generate_graph_edge_id


class GraphEdgeModelTests(unittest.TestCase):
    def test_deterministic_graph_edge_id(self):
        edge_id_1 = generate_graph_edge_id(
            source_node_id="n1",
            target_node_id="n2",
            relation=RelationType.DERIVED_FROM,
            source_record_ids=["ekr_1"],
        )
        edge_id_2 = generate_graph_edge_id(
            source_node_id="n1",
            target_node_id="n2",
            relation=RelationType.DERIVED_FROM,
            source_record_ids=["ekr_1"],
        )
        self.assertEqual(edge_id_1, edge_id_2)

    def test_edge_json_round_trip(self):
        edge = GraphEdge(
            edge_id=generate_graph_edge_id(
                source_node_id="n1",
                target_node_id="n2",
                relation=RelationType.LOCATED_IN,
                source_record_ids=["ekr_1"],
            ),
            source_node_id="n1",
            target_node_id="n2",
            relation=RelationType.LOCATED_IN,
            source_record_ids=["ekr_1"],
            evidence_ids=["ev_1"],
            provenance={"paper_id": "paper_01"},
            created_at="2026-07-23T00:00:00Z",
        )
        document = model_to_dict(edge)
        round_trip = json.loads(json.dumps(document))
        self.assertEqual(document["edge_id"], round_trip["edge_id"])
        self.assertEqual("LOCATED_IN", round_trip["relation"])


if __name__ == "__main__":
    unittest.main()
