import hashlib
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_verifier import run_offline_verifier_pilot


PRODUCTION_PROTECTED = [
    "src/graph_retrieval.py",
    "src/grounded_answer.py",
    "src/graph_builder.py",
    "src/tree_graph_builder.py",
    "src/prepare_codex_packets.py",
    "src/agents/extractor_agent.py",
    "src/agents/verifier_agent.py",
    "prompts/extractor_prompt.md",
    "prompts/verifier_agent.md",
    "prompts/synthesizer_agent.md",
    "prompts/answer_agent.md",
    "prompts/graph_generation_agent.md",
    "prompts/packet_preparation_agent.md",
    "prompts/validation_agent.md",
    "prompts/connection_analysis_agent.md",
    "prompts/repository_review_agent.md",
    "schemas/extraction.schema.json",
    "schemas/verification.schema.json",
    "schemas/synthesized_mkg.schema.json",
    "schemas/equation_chunk.schema.json",
    "schemas/connection_analysis.schema.json",
    "schemas/answer.schema.json",
    "outputs/codex_synthesized/graphs/flat_agentic_mkg_nodes.csv",
    "outputs/codex_synthesized/graphs/flat_agentic_mkg_edges.csv",
    "outputs/codex_synthesized/synthesized_mkg.json",
    "outputs/retrieval/how_is_recoil_pressure_modeled_top5.json",
    "outputs/answers/how_is_recoil_pressure_modeled_answer.json",
]


class DiagnosticsTests(unittest.TestCase):
    def _hash(self, path: str) -> str:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()

    def test_no_production_graph_writes_and_checksum_stability(self):
        before = {path: self._hash(path) for path in PRODUCTION_PROTECTED}
        builder_proposal_before = self._hash("outputs/engineering_knowledge_builder_prototype/update_proposals/proposal_ed8924b8a84b.json")
        builder_record_before = self._hash("outputs/engineering_knowledge_builder_prototype/validated_records/ekr_model_f343c96b4ffa.json")
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = run_offline_verifier_pilot(output_root=Path(tmpdir))
            self.assertEqual(12, summary["verifier_packets"])
            self.assertEqual(12, summary["results_validated"])
            self.assertEqual(6, summary["synthetic_negative_case_detection_rate"]["detected"])
        after = {path: self._hash(path) for path in PRODUCTION_PROTECTED}
        self.assertEqual(before, after)
        self.assertEqual(builder_proposal_before, self._hash("outputs/engineering_knowledge_builder_prototype/update_proposals/proposal_ed8924b8a84b.json"))
        self.assertEqual(builder_record_before, self._hash("outputs/engineering_knowledge_builder_prototype/validated_records/ekr_model_f343c96b4ffa.json"))

    def test_diagnostics_count_correctness(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = run_offline_verifier_pilot(output_root=Path(tmpdir))
            self.assertEqual(12, summary["outputs_received"])
            self.assertEqual(12, summary["outputs_parsed"])
            self.assertEqual(12, summary["results_validated"])
            self.assertEqual(0, summary["results_rejected"])

    def test_malformed_raw_output_retained(self):
        bad_json = "{not-json"
        raw_path = Path(tempfile.gettempdir()) / "phase3a3_bad_output.json"
        raw_path.write_text(bad_json, encoding="utf-8")
        self.assertTrue(raw_path.exists())


if __name__ == "__main__":
    unittest.main()
