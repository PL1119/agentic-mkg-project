import unittest
from tempfile import TemporaryDirectory

import networkx as nx
import pandas as pd

from src.graph_builder import build_flat_graph, save_graph
from src.tree_graph_builder import build_tree_graph, save_tree_graph
from src.visualization import draw_interactive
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
        self.assertEqual("paper_01_eq_001", graph.nodes["paper_01_eq_001"]["internal_id"])

    def test_tree_graph_uses_levels_and_display_labels(self):
        graph = build_tree_graph(self.synthesized)
        equation_node = "paper::paper_01::section::methods::page::2::equation::paper_01_eq_001"
        self.assertIn(equation_node, graph.nodes)
        self.assertEqual("Heat Equation", graph.nodes[equation_node]["label"])
        self.assertEqual("paper_01_eq_001", graph.nodes[equation_node]["internal_id"])
        self.assertEqual(3, graph.nodes[equation_node]["layer"])

    def test_saved_node_csvs_include_ids_and_display_columns(self):
        flat_graph = build_flat_graph(self.synthesized)
        tree_graph = build_tree_graph(self.synthesized)

        with TemporaryDirectory() as tmpdir:
            from pathlib import Path

            output_dir = Path(tmpdir)
            save_graph(flat_graph, "flat_agentic_mkg", output_dir=output_dir)
            save_tree_graph(tree_graph, output_dir=output_dir)

            flat_nodes = pd.read_csv(output_dir / "flat_agentic_mkg_nodes.csv")
            tree_nodes = pd.read_csv(output_dir / "tree_agentic_mkg_nodes.csv")

            self.assertTrue({"id", "node", "label", "display_label"}.issubset(flat_nodes.columns))
            self.assertTrue({"id", "node", "label", "display_label", "layer"}.issubset(tree_nodes.columns))
            self.assertIn("paper_01_eq_001", set(flat_nodes["id"]))
            self.assertIn("Heat Equation", set(flat_nodes["display_label"]))

    def test_interactive_html_contains_detail_panel_and_equation_metadata(self):
        tree_graph = build_tree_graph(self.synthesized)

        with TemporaryDirectory() as tmpdir:
            from pathlib import Path

            output_dir = Path(tmpdir)
            draw_interactive(tree_graph, "tree_agentic_mkg", tree=True, output_dir=output_dir)
            html = (output_dir / "tree_agentic_mkg.html").read_text(encoding="utf-8")

            self.assertIn("graph-detail-panel", html)
            self.assertIn("MathJax", html)
            self.assertIn("Heat Equation", html)
            self.assertIn("paper_01_eq_001", html)


if __name__ == "__main__":
    unittest.main()
