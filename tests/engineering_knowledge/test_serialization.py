import hashlib
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.engineering_knowledge.ids import generate_evidence_id, generate_record_id
from src.engineering_knowledge.models import (
    EngineeringKnowledgeRecord,
    Evidence,
    EvidenceStrength,
    EvidenceType,
    ExtractionStatus,
    Provenance,
    Quantity,
    RecordType,
    SourceScope,
    VerificationStatus,
)
from src.engineering_knowledge.serialization import (
    load_engineering_knowledge_record,
    load_json_file,
    model_to_dict,
    write_json_file,
)
from src.engineering_knowledge.validation import validate_engineering_knowledge_record


PROTECTED_FILES = [
    "src/graph_retrieval.py",
    "src/grounded_answer.py",
    "src/graph_builder.py",
    "src/tree_graph_builder.py",
    "src/prepare_codex_packets.py",
    "prompts/answer_agent.md",
    "prompts/connection_analysis_agent.md",
    "prompts/extractor_prompt.md",
    "prompts/graph_generation_agent.md",
    "prompts/packet_preparation_agent.md",
    "prompts/repository_review_agent.md",
    "prompts/synthesizer_agent.md",
    "prompts/validation_agent.md",
    "prompts/verifier_agent.md",
    "schemas/answer.schema.json",
    "schemas/connection_analysis.schema.json",
    "schemas/equation_chunk.schema.json",
    "schemas/extraction.schema.json",
    "schemas/synthesized_mkg.schema.json",
    "schemas/verification.schema.json",
    "outputs/codex_synthesized/graphs/flat_agentic_mkg_nodes.csv",
    "outputs/codex_synthesized/graphs/flat_agentic_mkg_edges.csv",
    "outputs/codex_synthesized/synthesized_mkg.json",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_record() -> EngineeringKnowledgeRecord:
    scope = SourceScope(
        paper_id="paper_05",
        source_file="paper_05.pdf",
        page=3,
        section_id="paper_05_section_optimization",
        section_name="2.1 Process parameter optimization",
    )
    evidence = Evidence(
        evidence_id=generate_evidence_id(
            paper_id="paper_05",
            source_file="paper_05.pdf",
            page=3,
            section_id="paper_05_section_optimization",
            evidence_text="A second-order polynomial function was used to describe the influence of three process parameters on porosity.",
        ),
        paper_id="paper_05",
        source_file="paper_05.pdf",
        page=3,
        section_id="paper_05_section_optimization",
        section_name="2.1 Process parameter optimization",
        evidence_text="A second-order polynomial function was used to describe the influence of three process parameters on porosity.",
        evidence_type=EvidenceType.TEXT,
        direct_quotation=False,
        extraction_agent="codex_extractor",
        evidence_strength=EvidenceStrength.MODERATE,
    )
    return EngineeringKnowledgeRecord(
        record_id=generate_record_id(
            record_type=RecordType.MODEL,
            paper_id=scope.paper_id,
            page=scope.page,
            section_id=scope.section_id,
            name="Porosity response surface",
        ),
        record_type=RecordType.MODEL,
        name="Porosity response surface",
        source_scope=scope,
        provenance=Provenance(
            paper_id="paper_05",
            source_file="paper_05.pdf",
            page=3,
            section_id="paper_05_section_optimization",
            section_name="2.1 Process parameter optimization",
            source_artifact="outputs/codex_synthesized/synthesized_mkg.json",
            extracting_actor="phase3a1_prototype",
            created_at="2026-07-21T12:00:00Z",
        ),
        extraction_status=ExtractionStatus.PROPOSED,
        verification_status=VerificationStatus.UNVERIFIED,
        created_by="phase3a1_prototype",
        created_at="2026-07-21T12:00:00Z",
        purpose="Estimate porosity from selected LPBF process parameters.",
        target_quantities=["porosity"],
        inputs=[
            Quantity(name="scanning speed", role="input"),
            Quantity(name="laser power", role="input"),
            Quantity(name="hatch distance", role="input"),
        ],
        outputs=[Quantity(name="porosity", role="output")],
        evidence=[evidence],
        evidence_strength=EvidenceStrength.MODERATE,
    )


class SerializationTests(unittest.TestCase):
    def test_json_round_trip(self):
        record = build_record()
        with TemporaryDirectory() as tmp:
            path = write_json_file(record, Path(tmp) / "record.json")
            loaded = load_engineering_knowledge_record(load_json_file(path))
            self.assertEqual(model_to_dict(record), model_to_dict(loaded))
            self.assertEqual([], validate_engineering_knowledge_record(loaded))

    def test_record_id_stays_stable_after_round_trip(self):
        record = build_record()
        with TemporaryDirectory() as tmp:
            path = write_json_file(record, Path(tmp) / "record.json")
            loaded = load_engineering_knowledge_record(json.loads(path.read_text(encoding="utf-8")))
            self.assertEqual(record.record_id, loaded.record_id)

    def test_production_files_remain_byte_for_byte_unchanged(self):
        before = {path: sha256(Path(path)) for path in PROTECTED_FILES}
        record = build_record()
        with TemporaryDirectory() as tmp:
            write_json_file(record, Path(tmp) / "record.json")
        after = {path: sha256(Path(path)) for path in PROTECTED_FILES}
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
