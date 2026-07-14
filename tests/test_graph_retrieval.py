import hashlib
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.graph_builder import build_flat_graph, save_graph
from src.graph_retrieval import retrieve_graph_matches, write_retrieval_outputs


FIXTURE_SYNTHESIZED = {
    "entities": [
        {
            "name": "paper_01_eq_001",
            "node_name": "Heat Equation",
            "type": "Equation",
            "description": "Heat transport balance",
            "papers": ["paper_01"],
            "pages": [2],
        },
        {
            "name": "paper_02_eq_001",
            "node_name": "Laser Heat Source",
            "type": "Model",
            "description": "Gaussian heat source model",
            "papers": ["paper_02"],
            "pages": [4],
        },
        {
            "name": "paper_03_eq_002",
            "node_name": "Temperature-dependent recoil pressure",
            "type": "Equation",
            "description": "Recoil pressure law",
            "papers": ["paper_03"],
            "pages": [3],
        },
    ],
    "triples": [
        {
            "source": "paper_03_eq_002",
            "source_type": "Equation",
            "relation": "has_input",
            "target": "surface temperature",
            "target_type": "Variable",
            "evidence": "The recoil pressure is calculated as a function of T.",
            "paper_ids": ["paper_03"],
            "pages": [3],
        },
        {
            "source": "paper_03_eq_002",
            "source_type": "Equation",
            "relation": "has_output",
            "target": "recoil pressure",
            "target_type": "Phenomenon",
            "evidence": "The equation calculates the temperature-dependent recoil pressure term.",
            "paper_ids": ["paper_03"],
            "pages": [3],
        },
        {
            "source": "paper_02_eq_001",
            "source_type": "Model",
            "relation": "has_output",
            "target": "laser heat source",
            "target_type": "Variable",
            "evidence": "Gaussian heat source outputs the laser heat source.",
            "paper_ids": ["paper_02"],
            "pages": [4],
        },
    ],
    "hierarchy": [
        {
            "paper_id": "paper_03",
            "title": "Example",
            "sections": [
                {
                    "id": "methods",
                    "name": "Methods",
                    "pages": [3],
                    "equations": [
                        {
                            "id": "paper_03_eq_002",
                            "equation_name": "Temperature-dependent recoil pressure",
                            "type": "Equation",
                            "page": 3,
                            "latex": r"\\hat{p}(T)=0.54P_a\\exp[-H_vM_m/R(1/T-1/T_v)]",
                            "inputs": ["surface temperature", "boiling temperature"],
                            "outputs": ["recoil pressure"],
                            "assumptions": ["surface temperature is above boiling"],
                            "phenomena": ["metal evaporation", "recoil pressure"],
                            "evidence": ["The recoil pressure term is an exponential function of temperature."],
                        }
                    ],
                }
            ],
        }
    ],
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_fixture_graph(tmpdir: Path) -> tuple[Path, Path]:
    graph = build_flat_graph(FIXTURE_SYNTHESIZED)
    graph_dir = tmpdir / "graphs"
    graph_dir.mkdir(parents=True, exist_ok=True)
    save_graph(graph, "flat_agentic_mkg", output_dir=graph_dir)

    synthesized_path = tmpdir / "synthesized_mkg.json"
    synthesized_path.write_text(json.dumps(FIXTURE_SYNTHESIZED, indent=2), encoding="utf-8")
    return graph_dir, synthesized_path


class GraphRetrievalTests(unittest.TestCase):
    def test_empty_query_is_rejected(self):
        with self.assertRaises(ValueError):
            retrieve_graph_matches("   ", top_k=5)

    def test_recoil_pressure_query_returns_relevant_equation(self):
        result = retrieve_graph_matches("How is recoil pressure modeled?", top_k=5)
        self.assertGreaterEqual(len(result["matches"]), 1)
        self.assertEqual("paper_03_eq_002", result["matches"][0]["node_id"])
        self.assertGreater(result["matches"][0]["score"], 0)
        self.assertEqual("paper_03", result["matches"][0]["paper_id"])
        self.assertEqual(3, result["matches"][0]["page"])
        self.assertTrue(result["matches"][0]["neighbors"])

    def test_gaussian_heat_source_query_returns_relevant_model(self):
        result = retrieve_graph_matches("Gaussian laser heat source", top_k=5)
        self.assertGreaterEqual(len(result["matches"]), 1)
        self.assertEqual("paper_04_eq_003", result["matches"][0]["node_id"])
        self.assertGreater(result["matches"][0]["score"], 0)

    def test_top_k_limit_is_respected(self):
        with TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            graph_dir, synthesized_path = build_fixture_graph(tmpdir)
            result = retrieve_graph_matches(
                "laser",
                top_k=2,
                graph_dir=graph_dir,
                synthesized_path=synthesized_path,
            )
            self.assertLessEqual(len(result["matches"]), 2)

    def test_results_are_ordered_by_score(self):
        with TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            graph_dir, synthesized_path = build_fixture_graph(tmpdir)
            result = retrieve_graph_matches(
                "pressure temperature",
                top_k=3,
                graph_dir=graph_dir,
                synthesized_path=synthesized_path,
            )
            scores = [match["score"] for match in result["matches"]]
            self.assertEqual(scores, sorted(scores, reverse=True))

    def test_one_hop_expansion_returns_neighbors_and_relations(self):
        with TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            graph_dir, synthesized_path = build_fixture_graph(tmpdir)
            result = retrieve_graph_matches(
                "How is recoil pressure modeled?",
                top_k=1,
                graph_dir=graph_dir,
                synthesized_path=synthesized_path,
            )
            match = result["matches"][0]
            neighbor_ids = {neighbor["node_id"] for neighbor in match["neighbors"]}
            self.assertIn("surface temperature", neighbor_ids)
            self.assertTrue(match["edges"])
            self.assertTrue(any(edge["relation"] == "has_input" for edge in match["edges"]))

    def test_stable_ids_and_provenance_are_preserved(self):
        result = retrieve_graph_matches("How is recoil pressure modeled?", top_k=1)
        match = result["matches"][0]
        self.assertEqual("paper_03_eq_002", match["node_id"])
        self.assertEqual("paper_03_eq_002", match["internal_id"])
        self.assertEqual("paper_03", match["paper_id"])
        self.assertEqual(3, match["page"])
        self.assertEqual("2. Numerical method", match["section_name"])

    def test_no_match_query_returns_empty_result(self):
        with TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            graph_dir, synthesized_path = build_fixture_graph(tmpdir)
            result = retrieve_graph_matches(
                "unicorn banana lattice",
                top_k=5,
                graph_dir=graph_dir,
                synthesized_path=synthesized_path,
            )
            self.assertEqual([], result["matches"])

    def test_retrieval_does_not_modify_existing_mkg(self):
        graph_dir = Path("outputs/codex_synthesized/graphs")
        synthesized_path = Path("outputs/codex_synthesized/synthesized_mkg.json")
        nodes_path = graph_dir / "flat_agentic_mkg_nodes.csv"
        edges_path = graph_dir / "flat_agentic_mkg_edges.csv"

        before = {
            "synth": sha256(synthesized_path),
            "nodes": sha256(nodes_path),
            "edges": sha256(edges_path),
        }
        with TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            output_json = tmpdir / "retrieval.json"
            output_html = tmpdir / "retrieval.html"
            result = retrieve_graph_matches("How is recoil pressure modeled?", top_k=2)
            write_retrieval_outputs(result, output_json, html_path=output_html)

        after = {
            "synth": sha256(synthesized_path),
            "nodes": sha256(nodes_path),
            "edges": sha256(edges_path),
        }
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
