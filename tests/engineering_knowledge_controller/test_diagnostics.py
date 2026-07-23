import hashlib
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_controller import run_offline_controller_pilot


PRODUCTION_PROTECTED = [
    "src/graph_retrieval.py",
    "src/grounded_answer.py",
    "src/graph_builder.py",
    "src/tree_graph_builder.py",
    "src/prepare_codex_packets.py",
    "src/agents/extractor_agent.py",
    "src/agents/verifier_agent.py",
    "app/streamlit_app.py",
    "prompts/extractor_prompt.md",
    "prompts/verifier_agent.md",
    "schemas/extraction.schema.json",
    "schemas/verification.schema.json",
    "outputs/codex_synthesized/graphs/flat_agentic_mkg_nodes.csv",
    "outputs/codex_synthesized/graphs/flat_agentic_mkg_edges.csv",
    "outputs/codex_synthesized/synthesized_mkg.json",
    "outputs/retrieval/how_is_recoil_pressure_modeled_top5.json",
    "outputs/answers/how_is_recoil_pressure_modeled_answer.json",
    "outputs/engineering_knowledge_verifier_prototype/reviewed_proposals/proposal_1fb5f45e554a.json",
    "outputs/engineering_knowledge_verifier_prototype/verification_results/ver_470a8383d82b.json",
]


class ControllerDiagnosticsTests(unittest.TestCase):
    def _hash(self, path: str) -> str:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()

    def test_controller_pilot_summary_counts(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = run_offline_controller_pilot(output_root=Path(tmpdir))
            self.assertEqual(12, summary["reviewed_proposals"])
            self.assertEqual(12, summary["held"])
            self.assertEqual(0, summary["accepted"])
            self.assertEqual(0, summary["rejected"])
            self.assertEqual(12, summary["traceability_completeness"]["complete"])

    def test_protected_files_remain_unchanged(self):
        before = {path: self._hash(path) for path in PRODUCTION_PROTECTED}
        with tempfile.TemporaryDirectory() as tmpdir:
            _ = run_offline_controller_pilot(output_root=Path(tmpdir))
        after = {path: self._hash(path) for path in PRODUCTION_PROTECTED}
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
