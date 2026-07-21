import json
import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_builder.input_packets import (
    build_pilot_packets,
    generate_packet_id,
    inspect_available_source_artifacts,
    validate_builder_input_packet_document,
)


class BuilderInputPacketTests(unittest.TestCase):
    def test_deterministic_packet_id(self):
        packet_id_1 = generate_packet_id(
            paper_id="paper_03",
            page=3,
            section_id="paper_03_section_model",
            chunk_id="paper_03_chunk",
            equation_id="paper_03_eq_002",
            equation_text="p_hat(T)=0.54P_aexp(...)",
        )
        packet_id_2 = generate_packet_id(
            paper_id="paper_03",
            page=3,
            section_id="paper_03_section_model",
            chunk_id="paper_03_chunk",
            equation_id="paper_03_eq_002",
            equation_text="p_hat(T)=0.54P_aexp(...)",
        )
        self.assertEqual(packet_id_1, packet_id_2)

    def test_packet_schema_validation_and_round_trip(self):
        packet = build_pilot_packets()[0]
        document = model_to_dict(packet)
        self.assertEqual([], validate_builder_input_packet_document(document))
        round_trip = json.loads(json.dumps(document))
        self.assertEqual(document["packet_id"], round_trip["packet_id"])

    def test_pilot_packet_selection_size(self):
        packets = build_pilot_packets()
        self.assertEqual(12, len(packets))

    def test_source_artifact_selection_prefers_verified_outputs(self):
        audit = inspect_available_source_artifacts()
        self.assertEqual("outputs/codex_verified/*.json", audit["selected_primary_source"])
        self.assertGreaterEqual(audit["artifact_counts"]["verified_outputs"], 5)


if __name__ == "__main__":
    unittest.main()
