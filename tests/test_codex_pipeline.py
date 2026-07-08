import unittest

import networkx as nx

from src.graph_builder import build_flat_graph
from src.tree_graph_builder import build_tree_graph
from src.validate_codex_outputs import validate_document


class CodexPipelineTests(unittest.TestCase):
    def setUp(self):
        self.synthesized = {
            "entities": [
                {
                    "name": "paper_01_eq_001",
                    "node_name": "Heat Equation",
                    "type": "Equation",
                    "description": "",
                    "papers": ["paper_01"],
                    "pages": [2],
                }
            ],
            "triples": [
                {
                    "source": "paper_01_eq_001", "source_type": "Equation", "relation": "has_input",
                    "target": "laser power", "target_type": "ProcessParameter", "evidence": "P is laser power",
                    "paper_ids": ["paper_01"], "pages": [2]
                }
            ],
            "hierarchy": [
                {
                    "paper_id": "paper_01", "title": "Example", "sections": [
                        {
                            "id": "methods", "name": "Methods", "pages": [2], "equations": [
                                {
                                    "id": "paper_01_eq_001", "equation_name": "Heat Equation", "type": "Equation", "page": 2,
                                    "inputs": ["laser power"], "outputs": ["temperature"],
                                    "assumptions": ["constant properties"], "phenomena": ["conduction"],
                                    "evidence": ["P is laser power"]
                                }
                            ]
                        }
                    ]
                }
            ]
        }

    def test_synthesis_contract_validates(self):
        self.assertEqual([], validate_document(self.synthesized, "synthesized_mkg.schema.json", "fixture"))

    def test_explicit_hierarchy_is_a_true_tree(self):
        graph = build_tree_graph(self.synthesized)
        self.assertTrue(nx.is_arborescence(graph))
        layers = {data["layer"] for _, data in graph.nodes(data=True)}
        self.assertEqual({0, 1, 2, 3, 4, 5}, layers)
        self.assertNotIn("pos", next(iter(graph.nodes(data=True)))[1])

    def test_flat_graph_uses_internal_node_ids_and_display_labels(self):
        graph = build_flat_graph(self.synthesized)
        self.assertIn("paper_01_eq_001", graph.nodes)
        self.assertEqual("Heat Equation", graph.nodes["paper_01_eq_001"]["label"])


if __name__ == "__main__":
    unittest.main()
