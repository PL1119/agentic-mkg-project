import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge_repair.approval_template import build_blank_approval_template
from src.engineering_knowledge_repair.repair import build_repair_packet
from src.engineering_knowledge_repair.serialization import load_json_document, model_to_dict, write_json_document
from src.engineering_knowledge_repair.source_loader import load_candidate_bundle
from src.engineering_knowledge_repair.validation import validate_human_approval_template
from src.engineering_knowledge_repair.workflow import PROTECTED_PATHS, run_evidence_repair_workflow


class EvidenceRepairWorkflowTests(unittest.TestCase):
    def test_repair_packet_id_is_deterministic(self):
        bundle = load_candidate_bundle("temperature_dependent_recoil_pressure")
        first = model_to_dict(build_repair_packet(bundle))
        second = model_to_dict(build_repair_packet(bundle))
        self.assertEqual(first["repair_packet_id"], second["repair_packet_id"])

    def test_provenance_is_preserved(self):
        bundle = load_candidate_bundle("effective_absorptivity_model")
        packet = model_to_dict(build_repair_packet(bundle))
        self.assertEqual(packet["paper_id"], "paper_02")
        self.assertIn("paper_02_section_model", packet["section_ids"])
        self.assertIn("paper_02_p003_displayed_equation_b29ffaa233", packet["chunk_ids"])

    def test_support_labels_include_inferred_without_upgrading_to_authoritative(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            result = run_evidence_repair_workflow(Path(temp_dir) / "repair")
            repaired = load_json_document(Path(temp_dir) / "repair" / "repaired_records" / "ekr_model_da243e9d3b62.json")
            self.assertFalse(repaired["authoritative"])
            self.assertTrue(repaired["human_review_required"])
            self.assertGreater(len(repaired["inferred_support_annotations"]), 0)

    def test_unknown_fields_are_preserved_instead_of_invented_units(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            run_evidence_repair_workflow(Path(temp_dir) / "repair")
            readiness = load_json_document(Path(temp_dir) / "repair" / "readiness" / "ekr_eq_d7bc51d39e69.json")
            self.assertEqual(readiness["units"], "UNKNOWN")

    def test_original_record_immutability(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            run_evidence_repair_workflow(Path(temp_dir) / "repair")
            repaired = load_json_document(Path(temp_dir) / "repair" / "repaired_records" / "ekr_eq_d7bc51d39e69.json")
            current_record = repaired["current_record"]
            self.assertIn("The SPH kernel W is considered to be a Wendland quintic kernel [23] with", str(current_record["variables"]))
            self.assertNotEqual(current_record["variables"], repaired["repaired_record"]["variables"])

    def test_human_approval_template_is_valid(self):
        template = model_to_dict(build_blank_approval_template("ekr_model_e9d8ea42bf35"))
        validate_human_approval_template(template)
        self.assertTrue(template["human_confirmation"])

    def test_protected_artifacts_are_not_modified(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            result = run_evidence_repair_workflow(Path(temp_dir) / "repair")
            self.assertTrue(result["protected_files_unchanged"])

    def test_review_packet_contains_required_sections(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            run_evidence_repair_workflow(Path(temp_dir) / "repair")
            packet = load_json_document(Path(temp_dir) / "repair" / "review_packets" / "ekr_model_e9d8ea42bf35.json")
            markdown = packet["markdown"]
            self.assertIn("## 16. Evidence table", markdown)
            self.assertIn("## 20. Available human decisions", markdown)
            self.assertIn("APPROVE_FOR_PROMOTION", markdown)

    def test_serialization_is_deterministic(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path_a = Path(temp_dir) / "a.json"
            path_b = Path(temp_dir) / "b.json"
            payload = {"z": 1, "a": [2, 3]}
            write_json_document(payload, path_a)
            write_json_document(payload, path_b)
            self.assertEqual(path_a.read_text(encoding="utf-8"), path_b.read_text(encoding="utf-8"))

    def test_workflow_generates_three_candidates_and_no_promotion(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            result = run_evidence_repair_workflow(Path(temp_dir) / "repair")
            self.assertEqual(result["candidates_processed"], 3)
            self.assertEqual(result["approved_or_promoted_records"], [])
            self.assertIsNone(result["graph_version_created"])
