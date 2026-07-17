import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.graph_builder import build_flat_graph, save_graph
from src.grounded_answer import (
    generate_grounded_answer,
    generate_and_write_grounded_answer,
    validate_grounded_answer,
)
from src.graph_retrieval import retrieve_graph_matches


FIXTURE_SYNTHESIZED = {
    "entities": [
        {
            "name": "paper_03_eq_001",
            "node_name": "Evaporation recoil force",
            "type": "Model",
            "description": "SPH surface-force contribution",
            "papers": ["paper_03"],
            "pages": [3],
        },
        {
            "name": "paper_03_eq_002",
            "node_name": "Temperature-dependent recoil pressure",
            "type": "Equation",
            "description": "Evaporation pressure relation",
            "papers": ["paper_03"],
            "pages": [3],
        },
        {
            "name": "surface temperature",
            "node_name": "surface temperature",
            "type": "Variable",
            "description": "Temperature T at a free-surface particle",
            "papers": ["paper_03"],
            "pages": [3],
        },
        {
            "name": "boiling temperature",
            "node_name": "boiling temperature",
            "type": "MaterialProperty",
            "description": "Material boiling temperature",
            "papers": ["paper_03"],
            "pages": [3],
        },
        {
            "name": "recoil pressure",
            "node_name": "recoil pressure",
            "type": "Phenomenon",
            "description": "Vapor-induced pressure on melt surface",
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
            "relation": "has_input",
            "target": "boiling temperature",
            "target_type": "MaterialProperty",
            "evidence": "Tv is the boiling temperature.",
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
            "source": "paper_03_eq_001",
            "source_type": "Model",
            "relation": "has_input",
            "target": "surface temperature",
            "target_type": "Variable",
            "evidence": "Surface temperature drives the recoil-force contribution.",
            "paper_ids": ["paper_03"],
            "pages": [3],
        },
    ],
    "hierarchy": [
        {
            "paper_id": "paper_03",
            "title": "Example",
            "sections": [
                {
                    "id": "paper_03_section_model",
                    "name": "2. Numerical method",
                    "pages": [3],
                    "equations": [
                        {
                            "id": "paper_03_eq_001",
                            "equation_name": "Evaporation recoil force",
                            "type": "Model",
                            "page": 3,
                            "latex": "F_i^{evap}=-(1/m_i)\\hat{p}_i(T)A_i n_i",
                            "inputs": ["surface temperature"],
                            "outputs": ["Evaporation recoil force"],
                            "assumptions": ["surface particle exposed to evaporation"],
                            "phenomena": ["recoil pressure", "keyhole formation"],
                            "evidence": [
                                "An additional force per unit mass associated with recoil pressure is included in the momentum equation."
                            ],
                        },
                        {
                            "id": "paper_03_eq_002",
                            "equation_name": "Temperature-dependent recoil pressure",
                            "type": "Equation",
                            "page": 3,
                            "latex": "\\hat{p}(T)=0.54P_a\\exp[-H_vM_m/R(1/T-1/T_v)]",
                            "inputs": ["surface temperature", "boiling temperature"],
                            "outputs": ["recoil pressure"],
                            "assumptions": [],
                            "phenomena": ["metal evaporation", "recoil pressure"],
                            "evidence": [
                                "The recoil pressure term is an exponential function of temperature and acts on melt-pool surface particles."
                            ],
                        },
                    ],
                }
            ],
        }
    ],
}


def build_fixture_graph(tmpdir: Path) -> tuple[Path, Path]:
    graph = build_flat_graph(FIXTURE_SYNTHESIZED)
    graph_dir = tmpdir / "graphs"
    graph_dir.mkdir(parents=True, exist_ok=True)
    save_graph(graph, "flat_agentic_mkg", output_dir=graph_dir)

    synthesized_path = tmpdir / "synthesized_mkg.json"
    synthesized_path.write_text(json.dumps(FIXTURE_SYNTHESIZED, indent=2), encoding="utf-8")
    return graph_dir, synthesized_path


class GroundedAnswerTests(unittest.TestCase):
    def _retrieval_result(self, query: str) -> dict:
        with TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            graph_dir, synthesized_path = build_fixture_graph(tmpdir)
            return retrieve_graph_matches(query, top_k=3, graph_dir=graph_dir, synthesized_path=synthesized_path)

    def test_generate_grounded_answer_uses_retrieved_equation_text(self):
        retrieval_result = self._retrieval_result("How is recoil pressure modeled?")
        answer = generate_grounded_answer(retrieval_result)

        self.assertEqual("grounded", answer["answer_status"])
        self.assertTrue(answer["relevant_equations"])
        self.assertEqual(
            "\\hat{p}(T)=0.54P_a\\exp[-H_vM_m/R(1/T-1/T_v)]",
            answer["relevant_equations"][0]["equation"],
        )
        self.assertEqual([], validate_grounded_answer(answer, retrieval_result))

    def test_supporting_edges_and_provenance_match_retrieval_result(self):
        retrieval_result = self._retrieval_result("How is recoil pressure modeled?")
        answer = generate_grounded_answer(retrieval_result)
        retrieval_edge_signatures = {
            (edge["source"], edge["relation"], edge["target"], edge["evidence"])
            for edge in retrieval_result["subgraph"]["edges"]
        }
        retrieval_node_ids = {node["node_id"] for node in retrieval_result["subgraph"]["nodes"]}

        for fact in answer["supporting_graph_facts"]:
            self.assertIn((fact["source"], fact["relation"], fact["target"], fact["evidence"]), retrieval_edge_signatures)
        for provenance in answer["provenance"]:
            self.assertIn(provenance["node_id"], retrieval_node_ids)
        self.assertEqual([], validate_grounded_answer(answer, retrieval_result))

    def test_invalid_answer_rejects_invented_node_equation_edge_and_provenance(self):
        retrieval_result = self._retrieval_result("How is recoil pressure modeled?")
        answer = generate_grounded_answer(retrieval_result)
        answer["relevant_equations"][0]["node_id"] = "invented_eq"
        answer["relevant_equations"][0]["equation"] = "invented equation"
        answer["supporting_graph_facts"][0]["target"] = "invented target"
        answer["provenance"][0]["paper_id"] = "paper_99"
        answer["confidence"] = 1.5

        errors = validate_grounded_answer(answer, retrieval_result)
        self.assertTrue(any("invented_eq" in error for error in errors))
        self.assertTrue(any("supporting_graph_facts" in error for error in errors))
        self.assertTrue(any("paper_id" in error for error in errors))
        self.assertTrue(any("confidence" in error for error in errors))

    def test_empty_retrieval_returns_insufficient_evidence(self):
        retrieval_result = {
            "query": "unicorn banana lattice",
            "top_k": 5,
            "retrieval_method": "tfidf_cosine",
            "matches": [],
            "subgraph": {"nodes": [], "edges": []},
        }
        answer = generate_grounded_answer(retrieval_result)

        self.assertEqual("insufficient_evidence", answer["answer_status"])
        self.assertEqual(0.0, answer["confidence"])
        self.assertIn("Insufficient retrieved evidence", answer["direct_answer"])
        self.assertEqual([], validate_grounded_answer(answer, retrieval_result))

    def test_generate_and_write_grounded_answer_saves_json_artifact(self):
        retrieval_result = self._retrieval_result("How is recoil pressure modeled?")
        with TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            answer, path = generate_and_write_grounded_answer(retrieval_result, output_path=tmpdir)
            self.assertTrue(path.exists())
            saved = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(answer["query"], saved["query"])
            self.assertEqual([], validate_grounded_answer(saved, retrieval_result))


if __name__ == "__main__":
    unittest.main()
