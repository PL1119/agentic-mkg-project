import hashlib
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_builder import run_offline_builder_pilot


PROTECTED_HASHES = {
    "src/graph_retrieval.py": "eb76d7694ed633d841a84131ca75531ea2fd237763002fa138db56ee8f906a86",
    "src/grounded_answer.py": "bceda40726595993bf1c178c77f479c4a91041798baf0bae1422ff43aa1c4a2c",
    "src/graph_builder.py": "fa907c97426534e18c2e745037a7fe52bc5dddfc992dedbc529e676865da83f8",
    "src/tree_graph_builder.py": "4f982c5e560f87731c3754235093a238d9d970663426b9804baa899d1e96212f",
    "src/prepare_codex_packets.py": "4d93b0157881fefdfb0bb98452a2e21c9f741a63990bd9b6b0088932d41819d6",
    "src/agents/extractor_agent.py": "3695be3853785121e1d96887dde0a20fddd87d95e128aadf66b6dfb8fd7a9668",
    "src/agents/verifier_agent.py": "2820d3bd484a27470ee2eb819b31a7cdcb56e42e4dd8ee92f1a700053192f17c",
    "prompts/extractor_prompt.md": "68e5ddbe7f438a3589c7587720faf05c567be72e2dd2cdbdcd5cbd2b241adaf1",
    "prompts/verifier_agent.md": "1bf19c2f72ca052f8ff1a4d025a1f77058798293a9eb08cf93afd41d1bed631c",
    "prompts/synthesizer_agent.md": "3ef26fc23c8527d4270e467c81e803f4ac58a9da72c8c1b9bf5212ffb29bc556",
    "prompts/answer_agent.md": "cd123b7fe1e26c637f3287df8f762e3fc911683bd5251d72eaf825e0eddc92fb",
    "prompts/graph_generation_agent.md": "a3f48b7698a6a38c3029146a893873541d4048cb5dfefc73970ff16f0aae97ac",
    "prompts/packet_preparation_agent.md": "f1c092048db00a1c24490660539d7b2c1f478b3dcd1713992121352fa7d20d07",
    "prompts/validation_agent.md": "88131c728872e2f1277987394896aa06008b7f60839cb28c6a7de23a005f2d10",
    "prompts/connection_analysis_agent.md": "cf1f93cc4c92fd9bbcfff8fc82d025d34d283692c441f0cd0f770840c583f653",
    "prompts/repository_review_agent.md": "2e22733f3b84e872d1711dcc272544cdd3b025e090c736774f4c993b28f63f00",
    "schemas/extraction.schema.json": "aa3af684b49459cb23bdea1aefd18c71bdb80c56beee38937b27379d448e2d86",
    "schemas/verification.schema.json": "c5691ee7d31eb90a8d784592c31039562eaaa6743df03cb8fc7401891dde7d2d",
    "schemas/synthesized_mkg.schema.json": "f9d59c05144e6647984c054c275e673d9aac1b770e492a228102572103101f3b",
    "schemas/equation_chunk.schema.json": "67129f32799e60cca65d42e1affdc22ea1dde0b6b3d3fba80f589bf501c0d29e",
    "schemas/connection_analysis.schema.json": "5e6aa998d6e3b693f4d656f0aeb31b51c0f6f928e0a030d43e2c2f4c1fd1a0bd",
    "schemas/answer.schema.json": "435e93b0c6587f97ec520ff8157739d213d42e7dbe0e2f15f5fd4218dbf1d5bf",
    "outputs/codex_synthesized/graphs/flat_agentic_mkg_nodes.csv": "a8354bf2a42e4a76505fa0744886d1c17ff508a169c303dda6f05a34b7f163df",
    "outputs/codex_synthesized/graphs/flat_agentic_mkg_edges.csv": "ede8be9a54147bd60677c3d254239a476948ce46b548070a2ecb6e7c7c3d0e62",
    "outputs/codex_synthesized/synthesized_mkg.json": "ee8b5c4f8e27e501b0524ae815d7edfdc9c9a0c6c7673c95e81c09652356d73d",
    "outputs/retrieval/how_is_recoil_pressure_modeled_top5.json": "50d9c9e1314fee540ea46b3a193951b37af864a2bae7343f416a9979045e8f8c",
    "outputs/answers/how_is_recoil_pressure_modeled_answer.json": "12eca36971e04ca3eb52c9189828d6bb3b52512cdb5da4ef941aa53eb58d069b"
}


def _normalized_sha256(path: Path) -> str:
    payload = path.read_bytes()
    if path.suffix == ".json" and {"outputs", "retrieval"} <= set(path.parts) or path.suffix == ".json" and {"outputs", "answers"} <= set(path.parts):
        payload = payload.replace(b"\r\n", b"\n")
    return hashlib.sha256(payload).hexdigest()


class DiagnosticsTests(unittest.TestCase):
    def test_diagnostics_count_correctness_and_isolation(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            summary = run_offline_builder_pilot(output_root=Path(tmpdir))
            self.assertEqual(12, summary["input_packets"])
            self.assertEqual(summary["records_validated"], summary["proposals_generated"])
            self.assertEqual(0, summary["records_rejected"])
            self.assertTrue((Path(tmpdir) / "diagnostics" / "summary.json").exists())

    def test_pilot_artifacts_isolated_from_production(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            run_offline_builder_pilot(output_root=Path(tmpdir))
            self.assertFalse((Path(tmpdir) / "outputs" / "codex_synthesized").exists())

    def test_protected_production_file_checksum_stability(self):
        for relative_path, expected_hash in PROTECTED_HASHES.items():
            actual_hash = _normalized_sha256(Path(relative_path))
            self.assertEqual(expected_hash, actual_hash, relative_path)


if __name__ == "__main__":
    unittest.main()
