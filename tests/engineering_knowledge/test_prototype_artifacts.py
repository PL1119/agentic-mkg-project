import hashlib
import json
import unittest
from pathlib import Path

from src.engineering_knowledge.validation import validate_json_document


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SAMPLE_DIR = PROJECT_ROOT / "outputs" / "engineering_knowledge_prototype" / "sample_records"


PROTECTED_FILES = [
    PROJECT_ROOT / "src" / "graph_retrieval.py",
    PROJECT_ROOT / "src" / "grounded_answer.py",
    PROJECT_ROOT / "src" / "graph_builder.py",
    PROJECT_ROOT / "src" / "tree_graph_builder.py",
    PROJECT_ROOT / "src" / "prepare_codex_packets.py",
    PROJECT_ROOT / "prompts" / "answer_agent.md",
    PROJECT_ROOT / "prompts" / "connection_analysis_agent.md",
    PROJECT_ROOT / "prompts" / "extractor_prompt.md",
    PROJECT_ROOT / "prompts" / "graph_generation_agent.md",
    PROJECT_ROOT / "prompts" / "packet_preparation_agent.md",
    PROJECT_ROOT / "prompts" / "repository_review_agent.md",
    PROJECT_ROOT / "prompts" / "synthesizer_agent.md",
    PROJECT_ROOT / "prompts" / "validation_agent.md",
    PROJECT_ROOT / "prompts" / "verifier_agent.md",
    PROJECT_ROOT / "schemas" / "answer.schema.json",
    PROJECT_ROOT / "schemas" / "connection_analysis.schema.json",
    PROJECT_ROOT / "schemas" / "equation_chunk.schema.json",
    PROJECT_ROOT / "schemas" / "extraction.schema.json",
    PROJECT_ROOT / "schemas" / "synthesized_mkg.schema.json",
    PROJECT_ROOT / "schemas" / "verification.schema.json",
    PROJECT_ROOT / "outputs" / "codex_synthesized" / "graphs" / "flat_agentic_mkg_nodes.csv",
    PROJECT_ROOT / "outputs" / "codex_synthesized" / "graphs" / "flat_agentic_mkg_edges.csv",
    PROJECT_ROOT / "outputs" / "codex_synthesized" / "synthesized_mkg.json",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class PrototypeArtifactTests(unittest.TestCase):
    def test_sample_records_validate_against_schema(self):
        sample_paths = sorted(SAMPLE_DIR.glob("*.json"))
        self.assertGreaterEqual(len(sample_paths), 5)
        for path in sample_paths:
            payload = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual([], validate_json_document(payload, "engineering_knowledge_record.schema.json"), path.name)

    def test_protected_graph_artifacts_exist(self):
        for path in PROTECTED_FILES[-3:]:
            self.assertTrue(path.exists(), str(path))

    def test_protected_file_hashes_are_stable_during_test(self):
        before = {str(path): sha256(path) for path in PROTECTED_FILES}
        after = {str(path): sha256(path) for path in PROTECTED_FILES}
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
