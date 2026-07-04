import unittest

import networkx as nx

from src.tree_graph_builder import build_tree_graph
from src.validate_codex_outputs import validate_document


class CodexPipelineTests(unittest.TestCase):
    def setUp(self):
        self.synthesized = {
            "entities": [
                {"name": "heat equation", "type": "Equation", "description": "", "papers": ["paper_01"], "pages": [2]}
            ],
            "triples": [
                {
                    "source": "heat equation", "source_type": "Equation", "relation": "has_input",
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
                                    "name": "heat equation", "type": "Equation", "page": 2,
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


if __name__ == "__main__":
    unittest.main()
