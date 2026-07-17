import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from src.prepare_codex_packets import prepare_extractor_packets


FIXTURE_PAPERS = [
    {
        "paper_id": "paper_01",
        "file_name": "paper_01.pdf",
        "pages": [
            {
                "paper_id": "paper_01",
                "file_name": "paper_01.pdf",
                "page": 1,
                "text": "Full page one text.",
                "image_path": str(Path.cwd() / "outputs" / "page_images" / "paper_01" / "page_001.png"),
            },
            {
                "paper_id": "paper_01",
                "file_name": "paper_01.pdf",
                "page": 2,
                "text": "Full page two text.",
                "image_path": str(Path.cwd() / "outputs" / "page_images" / "paper_01" / "page_002.png"),
            },
        ],
    },
    {
        "paper_id": "paper_02",
        "file_name": "paper_02.pdf",
        "pages": [
            {
                "paper_id": "paper_02",
                "file_name": "paper_02.pdf",
                "page": 4,
                "text": "Second paper page text.",
                "image_path": str(Path.cwd() / "outputs" / "page_images" / "paper_02" / "page_004.png"),
            }
        ],
    },
]

FIXTURE_CHUNKS = {
    "paper_01": {
        "paper_id": "paper_01",
        "file_name": "paper_01.pdf",
        "chunks": [
            {
                "chunk_id": "paper_01_chunk_001",
                "paper_id": "paper_01",
                "page": 2,
                "section_id": "sec_a",
                "section_name": "Model",
                "source_file": "paper_01.pdf",
                "anchor_type": "displayed_equation",
                "equation_text": "q=2AP/(pi R^2)",
                "context": "Gaussian source equation with variable definitions.",
                "variable_definitions": ["A is absorptivity.", "R is beam radius."],
                "provenance": {
                    "text_source": "outputs/texts/papers_text_and_images.json",
                    "page_image_path": "outputs/page_images/paper_01/page_002.png",
                },
            },
            {
                "chunk_id": "paper_01_chunk_002",
                "paper_id": "paper_01",
                "page": 2,
                "section_id": "sec_a",
                "section_name": "Model",
                "source_file": "paper_01.pdf",
                "anchor_type": "boundary_condition_block",
                "equation_text": "",
                "context": "Boundary condition at the free surface.",
                "variable_definitions": [],
                "provenance": {
                    "text_source": "outputs/texts/papers_text_and_images.json",
                    "page_image_path": "outputs/page_images/paper_01/page_002.png",
                },
            },
        ],
    },
    "paper_02": {
        "paper_id": "paper_02",
        "file_name": "paper_02.pdf",
        "chunks": [],
    },
}


class PrepareCodexPacketsTests(unittest.TestCase):
    def test_page_mode_packet_structure_remains_full_page(self):
        with TemporaryDirectory() as tmp:
            output_dir = Path(tmp)
            with patch("src.prepare_codex_packets.load_papers", return_value=FIXTURE_PAPERS):
                packet_paths = prepare_extractor_packets(output_dir=output_dir)
            packet = json.loads(packet_paths[0].read_text(encoding="utf-8"))
            self.assertNotIn("chunking_mode", packet)
            self.assertEqual(2, len(packet["pages"]))
            self.assertEqual("Full page one text.", packet["pages"][0]["text"])
            self.assertEqual({"page", "text", "image_path"}, set(packet["pages"][0].keys()))

    def test_math_mode_reads_chunk_artifacts_and_preserves_metadata(self):
        with TemporaryDirectory() as tmp:
            output_dir = Path(tmp)
            with patch("src.prepare_codex_packets.load_papers", return_value=FIXTURE_PAPERS), patch(
                "src.prepare_codex_packets.load_math_chunk_artifacts", return_value=FIXTURE_CHUNKS
            ):
                packet_paths = prepare_extractor_packets(chunking_mode="math", output_dir=output_dir)
            packet = json.loads(packet_paths[0].read_text(encoding="utf-8"))
            self.assertEqual("math", packet["chunking_mode"])
            self.assertEqual(2, len(packet["pages"]))
            self.assertEqual("paper_01_chunk_001", packet["pages"][0]["chunk_id"])
            self.assertEqual("sec_a", packet["pages"][0]["section_id"])
            self.assertEqual("outputs/page_images/paper_01/page_002.png", packet["pages"][0]["image_path"])
            self.assertTrue(packet["pages"][0]["mathematical_chunk"])

    def test_multiple_chunks_from_same_page_remain_separate(self):
        with TemporaryDirectory() as tmp:
            output_dir = Path(tmp)
            with patch("src.prepare_codex_packets.load_papers", return_value=FIXTURE_PAPERS), patch(
                "src.prepare_codex_packets.load_math_chunk_artifacts", return_value=FIXTURE_CHUNKS
            ):
                packet_paths = prepare_extractor_packets(chunking_mode="math", output_dir=output_dir)
            packet = json.loads(packet_paths[0].read_text(encoding="utf-8"))
            self.assertEqual([2, 2], [entry["page"] for entry in packet["pages"]])
            self.assertEqual(
                ["paper_01_chunk_001", "paper_01_chunk_002"],
                [entry["chunk_id"] for entry in packet["pages"]],
            )

    def test_missing_math_chunk_directory_raises_without_fallback(self):
        with TemporaryDirectory() as tmp:
            output_dir = Path(tmp)
            with patch("src.prepare_codex_packets.load_papers", return_value=FIXTURE_PAPERS), patch(
                "src.prepare_codex_packets.load_math_chunk_artifacts", side_effect=FileNotFoundError("missing manifest")
            ):
                with self.assertRaises(RuntimeError):
                    prepare_extractor_packets(chunking_mode="math", output_dir=output_dir)

    def test_explicit_page_fallback_is_used(self):
        with TemporaryDirectory() as tmp:
            output_dir = Path(tmp)
            with patch("src.prepare_codex_packets.load_papers", return_value=FIXTURE_PAPERS), patch(
                "src.prepare_codex_packets.load_math_chunk_artifacts", side_effect=FileNotFoundError("missing manifest")
            ):
                packet_paths = prepare_extractor_packets(
                    chunking_mode="math",
                    fallback_to_page=True,
                    output_dir=output_dir,
                )
            packet = json.loads(packet_paths[0].read_text(encoding="utf-8"))
            diagnostics = json.loads((output_dir / "diagnostics.json").read_text(encoding="utf-8"))
            self.assertNotIn("chunking_mode", packet)
            self.assertTrue(diagnostics["fallback_events"])
            self.assertEqual("page", diagnostics["mode_used"])

    def test_deterministic_packet_output(self):
        with TemporaryDirectory() as tmp:
            output_dir = Path(tmp)
            with patch("src.prepare_codex_packets.load_papers", return_value=FIXTURE_PAPERS), patch(
                "src.prepare_codex_packets.load_math_chunk_artifacts", return_value=FIXTURE_CHUNKS
            ):
                first_paths = prepare_extractor_packets(chunking_mode="math", output_dir=output_dir)
                first = [path.read_text(encoding="utf-8") for path in first_paths]
                second_paths = prepare_extractor_packets(chunking_mode="math", output_dir=output_dir)
                second = [path.read_text(encoding="utf-8") for path in second_paths]
            self.assertEqual(first, second)

    def test_separate_output_directories_and_zero_chunk_paper(self):
        with TemporaryDirectory() as tmp:
            page_dir = Path(tmp) / "page_mode"
            math_dir = Path(tmp) / "math_mode"
            with patch("src.prepare_codex_packets.load_papers", return_value=FIXTURE_PAPERS):
                prepare_extractor_packets(output_dir=page_dir)
            with patch("src.prepare_codex_packets.load_papers", return_value=FIXTURE_PAPERS), patch(
                "src.prepare_codex_packets.load_math_chunk_artifacts", return_value=FIXTURE_CHUNKS
            ):
                prepare_extractor_packets(chunking_mode="math", output_dir=math_dir)
            self.assertTrue((page_dir / "paper_01_extractor_packet.json").exists())
            self.assertTrue((math_dir / "paper_01_extractor_packet.json").exists())
            diagnostics = json.loads((math_dir / "diagnostics.json").read_text(encoding="utf-8"))
            self.assertIn("paper_02", diagnostics["papers_with_zero_mathematical_chunks"])


if __name__ == "__main__":
    unittest.main()
