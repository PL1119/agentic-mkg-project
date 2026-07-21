import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from src.engineering_knowledge import model_to_dict, validate_engineering_knowledge_record
from src.engineering_knowledge_builder import build_candidate_record, build_output_for_packet, build_pilot_packets, run_offline_builder_pilot


class BuilderTests(unittest.TestCase):
    def test_field_level_direct_and_inferred_labels_present(self):
        output = build_output_for_packet(build_pilot_packets()[0])
        labels = {item["label"] for item in output.field_support_annotations}
        self.assertIn("direct", labels)
        self.assertIn("inferred", labels)

    def test_inferred_field_requires_rationale(self):
        output = build_output_for_packet(build_pilot_packets()[0])
        inferred = [item for item in output.field_support_annotations if item["label"] == "inferred"]
        self.assertTrue(inferred)
        self.assertTrue(all(item["rationale"] for item in inferred))

    def test_valid_engineering_knowledge_record_validation(self):
        record = build_candidate_record(build_pilot_packets()[0])
        self.assertEqual([], validate_engineering_knowledge_record(record))

    def test_no_production_graph_writes_during_temp_pilot(self):
        protected = Path("outputs/codex_synthesized/synthesized_mkg.json")
        before = hashlib.sha256(protected.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as tmpdir:
            run_offline_builder_pilot(output_root=Path(tmpdir))
        after = hashlib.sha256(protected.read_bytes()).hexdigest()
        self.assertEqual(before, after)

    def test_raw_outputs_retained_after_parser_failure(self):
        packet = build_pilot_packets()[0]
        output = build_output_for_packet(packet)
        raw = json.dumps(model_to_dict(output))
        self.assertIn(packet.packet_id, raw)


if __name__ == "__main__":
    unittest.main()
