import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.equation_chunking import (
    build_chunk_artifacts,
    detect_chunks_for_page,
    portable_path,
    validate_chunk_artifact,
    write_chunk_artifacts,
)


class EquationChunkingTests(unittest.TestCase):
    def setUp(self):
        self.papers = [
            {
                "paper_id": "paper_99",
                "file_name": "paper_99_example.pdf",
                "pages": [
                    {
                        "paper_id": "paper_99",
                        "file_name": "paper_99_example.pdf",
                        "page": 3,
                        "text": """
                        2. Numerical model

                        The temperature field is governed by the following equation.
                        k_m\\nabla^2 T = \\rho C_p (\\partial T / \\partial t - V \\partial T / \\partial y)
                        where T denotes temperature and V is the scan speed.

                        We assume constant thermal conductivity in the melt pool.
                        """,
                        "image_path": str(Path("outputs") / "page_images" / "paper_99" / "page_003.png"),
                    }
                ],
            }
        ]
        self.section_lookup = {("paper_99", 3): {"section_id": "sec_model", "section_name": "2. Numerical model"}}

    def test_detect_chunks_for_page_extracts_equation_context_and_definitions(self):
        chunks, skipped = detect_chunks_for_page(self.papers[0]["pages"][0], self.section_lookup)
        self.assertFalse(skipped)
        self.assertTrue(chunks)
        self.assertEqual(1, len(chunks))
        self.assertEqual("paper_99", chunks[0]["paper_id"])
        self.assertEqual(3, chunks[0]["page"])
        self.assertEqual("sec_model", chunks[0]["section_id"])
        self.assertIn("temperature", " ".join(chunks[0]["variable_definitions"]).lower())
        self.assertIn("k_m\\nabla^2 T", chunks[0]["context"])
        self.assertIn("We assume constant thermal conductivity", chunks[0]["context"])

    def test_build_chunk_artifacts_reports_diagnostics(self):
        artifacts, diagnostics = build_chunk_artifacts(papers=self.papers, section_lookup=self.section_lookup)
        self.assertEqual(1, diagnostics["papers_processed"])
        self.assertEqual(1, diagnostics["pages_processed"])
        self.assertEqual(1, diagnostics["chunk_count"])
        self.assertIn("displayed_equation", diagnostics["anchor_type_counts"])
        self.assertEqual(1, artifacts[0]["chunk_count"])
        self.assertEqual([], validate_chunk_artifact(artifacts[0]))
        self.assertEqual(0, diagnostics["near_duplicate_chunk_pairs"])

    def test_write_chunk_artifacts_creates_relative_manifest_entries(self):
        with TemporaryDirectory() as tmp:
            output_dir = Path(tmp)
            artifacts, diagnostics, written_paths = write_chunk_artifacts(
                output_dir=output_dir,
                papers=self.papers,
                section_lookup=self.section_lookup,
            )
            self.assertTrue((output_dir / "paper_99_chunks.json").exists())
            manifest = json.loads((output_dir / "manifest.json").read_text(encoding="utf-8"))
            self.assertTrue(manifest["artifacts"])
            self.assertNotIn("C:\\", json.dumps(manifest))
            self.assertEqual(artifacts[0]["chunk_count"], diagnostics["chunk_count"])
            self.assertGreaterEqual(len(written_paths), 3)

    def test_portable_path_avoids_absolute_workspace_leakage(self):
        project_path = Path.cwd() / "outputs" / "page_images" / "paper_01" / "page_001.png"
        self.assertEqual("outputs/page_images/paper_01/page_001.png", portable_path(project_path))

    def test_false_positive_reference_and_composition_lines_are_filtered(self):
        papers = [
            {
                "paper_id": "paper_98",
                "file_name": "paper_98_example.pdf",
                "pages": [
                    {
                        "paper_id": "paper_98",
                        "file_name": "paper_98_example.pdf",
                        "page": 1,
                        "text": """
                        Ti-0.44O-0.5Fe-0.08C-0.4Si-0.1Au
                        Figure 1. Temperature distribution.
                        doi:10.1007/978-3-031-17425-4_46
                        """,
                        "image_path": str(Path("outputs") / "page_images" / "paper_98" / "page_001.png"),
                    }
                ],
            }
        ]
        artifacts, diagnostics = build_chunk_artifacts(papers=papers, section_lookup={})
        self.assertEqual(0, artifacts[0]["chunk_count"])
        self.assertEqual(0, diagnostics["chunk_count"])

    def test_relationship_chunk_is_trimmed_to_local_sentence_group(self):
        papers = [
            {
                "paper_id": "paper_97",
                "file_name": "paper_97_example.pdf",
                "pages": [
                    {
                        "paper_id": "paper_97",
                        "file_name": "paper_97_example.pdf",
                        "page": 2,
                        "text": """
                        Laser power affects melt pool width. The width scales with normalized enthalpy.
                        This trend remains stable across the reported cases. Additional narrative follows here.
                        """,
                        "image_path": str(Path("outputs") / "page_images" / "paper_97" / "page_002.png"),
                    }
                ],
            }
        ]
        chunks, skipped = detect_chunks_for_page(papers[0]["pages"][0], {})
        self.assertFalse(skipped)
        self.assertEqual(1, len(chunks))
        self.assertEqual("scientific_relationship", chunks[0]["anchor_type"])
        self.assertIn("scales with normalized enthalpy", chunks[0]["context"])
        self.assertNotIn("Additional narrative follows here", chunks[0]["context"])


if __name__ == "__main__":
    unittest.main()
