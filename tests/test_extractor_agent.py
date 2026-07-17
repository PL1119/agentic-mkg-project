import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.agents.extractor_agent import (
    build_system_prompt,
    build_text_prompt,
    detect_chunking_mode,
    rule_based_fallback_extract,
    run_packet_directory,
)
from src.validate_codex_outputs import validate_document


PAGE_PACKET = {
    "paper_id": "paper_01",
    "file_name": "paper_01.pdf",
    "pages": [
        {"page": 1, "text": "Heat equation on the first page.", "image_path": "outputs/page_images/paper_01/page_001.png"}
    ],
}

MATH_PACKET = {
    "paper_id": "paper_02",
    "file_name": "paper_02.pdf",
    "chunking_mode": "math",
    "source_chunk_manifest": "outputs/math_chunks/manifest.json",
    "pages": [
        {
            "page": 3,
            "text": "Gaussian heat source model with q=2AP/(pi R^2).",
            "image_path": "outputs/page_images/paper_02/page_003.png",
            "chunk_id": "paper_02_chunk_001",
            "chunk_index": 1,
            "section_id": "sec_model",
            "section_name": "Model",
            "anchor_type": "displayed_equation",
            "equation_text": "q=2AP/(pi R^2)",
            "variable_definitions": ["A denotes absorptivity", "R is beam radius"],
            "source_file": "paper_02.pdf",
            "source_provenance": {"page_image_path": "outputs/page_images/paper_02/page_003.png"},
            "mathematical_chunk": True,
        },
        {
            "page": 3,
            "text": "Boundary condition at the surface.",
            "image_path": "outputs/page_images/paper_02/page_003.png",
            "chunk_id": "paper_02_chunk_002",
            "chunk_index": 2,
            "section_id": "sec_model",
            "section_name": "Model",
            "anchor_type": "boundary_condition_block",
            "equation_text": "",
            "variable_definitions": [],
            "source_file": "paper_02.pdf",
            "source_provenance": {"page_image_path": "outputs/page_images/paper_02/page_003.png"},
            "mathematical_chunk": True,
        },
    ],
}


class ExtractorAgentTests(unittest.TestCase):
    def test_mode_detection_prefers_explicit_metadata(self):
        self.assertEqual("page", detect_chunking_mode(PAGE_PACKET))
        self.assertEqual("math", detect_chunking_mode(MATH_PACKET))

    def test_system_prompt_contains_mode_specific_guidance(self):
        self.assertIn("Current packet mode: page", build_system_prompt(PAGE_PACKET))
        self.assertIn("Current packet mode: math", build_system_prompt(MATH_PACKET))

    def test_text_prompt_preserves_math_chunk_metadata(self):
        text_prompt = build_text_prompt(MATH_PACKET)
        self.assertIn('"chunking_mode": "math"', text_prompt)
        self.assertIn('"chunk_id": "paper_02_chunk_001"', text_prompt)
        self.assertIn('"anchor_type": "displayed_equation"', text_prompt)
        self.assertIn('"variable_definitions"', text_prompt)

    def test_page_mode_prompt_remains_backward_compatible(self):
        text_prompt = build_text_prompt(PAGE_PACKET)
        self.assertIn('"chunking_mode": "page"', text_prompt)
        self.assertNotIn('"chunk_id"', text_prompt)

    def test_rule_based_fallback_preserves_chunk_provenance_where_schema_allows(self):
        result = rule_based_fallback_extract(MATH_PACKET)
        self.assertEqual("paper_02", result["paper_id"])
        self.assertTrue(any("chunk_id=paper_02_chunk_001" in eq["evidence"] for eq in result["equations"]))
        self.assertEqual([], validate_document(result, "extraction.schema.json", "fixture"))

    def test_missing_optional_chunk_fields_and_empty_context_are_safe(self):
        packet = json.loads(json.dumps(MATH_PACKET))
        packet["pages"][0].pop("variable_definitions")
        packet["pages"][1]["text"] = ""
        result = rule_based_fallback_extract(packet)
        self.assertEqual([], validate_document(result, "extraction.schema.json", "fixture"))

    def test_deterministic_prompt_construction(self):
        self.assertEqual(build_text_prompt(MATH_PACKET), build_text_prompt(MATH_PACKET))

    def test_run_packet_directory_writes_isolated_outputs_and_diagnostics(self):
        with TemporaryDirectory() as tmp:
            packet_dir = Path(tmp) / "packets"
            output_dir = Path(tmp) / "extractions"
            packet_dir.mkdir(parents=True, exist_ok=True)
            (packet_dir / "paper_02_extractor_packet.json").write_text(json.dumps(MATH_PACKET), encoding="utf-8")
            diagnostics = run_packet_directory(packet_dir=packet_dir, output_dir=output_dir)
            self.assertTrue((output_dir / "paper_02_extraction.json").exists())
            self.assertTrue((output_dir / "diagnostics.json").exists())
            self.assertEqual("math", diagnostics["mode"])
            self.assertEqual(1, diagnostics["papers_processed"])


if __name__ == "__main__":
    unittest.main()
