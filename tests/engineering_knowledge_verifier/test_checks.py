import json
import unittest
from pathlib import Path

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_verifier import build_verifier_packets, run_deterministic_checks
from src.engineering_knowledge_verifier.verifier import _apply_case_spec


class DeterministicCheckTests(unittest.TestCase):
    def _base_packet(self):
        return model_to_dict(build_verifier_packets()[0])

    def test_deterministic_id_and_linkage_checks(self):
        packet = self._base_packet()
        _, failures = run_deterministic_checks(packet)
        self.assertEqual([], failures)

    def test_validity_range_ordering_check(self):
        packet = self._base_packet()
        packet["engineering_record"]["validity_ranges"] = [
            {
                "quantity": "temperature",
                "lower_bound": 1000.0,
                "upper_bound": 300.0,
                "lower_inclusive": True,
                "upper_inclusive": True,
                "unit": {"unit_text": "K"},
                "source_evidence": []
            }
        ]
        results, failures = run_deterministic_checks(packet)
        self.assertTrue(any(item.category.value == "VALIDITY_RANGE" and item.status.value == "unsupported" for item in results))
        self.assertTrue(any("reversed bounds" in failure for failure in failures))

    def test_implementation_step_sequence_check(self):
        packet = self._base_packet()
        packet["engineering_record"]["implementation_procedure"][0]["order"] = 2
        packet["engineering_record"]["implementation_procedure"][1]["order"] = 1
        results, failures = run_deterministic_checks(packet)
        self.assertTrue(any(item.category.value == "IMPLEMENTATION" and item.status.value == "unsupported" for item in results))
        self.assertTrue(any("ordering" in failure for failure in failures))

    def test_missing_required_input_detection(self):
        packet = self._base_packet()
        packet["implementation_guidance"][0]["required_inputs"] = []
        packet["engineering_record"]["implementation_procedure"][0]["required_inputs"] = []
        results, failures = run_deterministic_checks(packet)
        self.assertTrue(any(item.category.value == "IMPLEMENTATION" and item.status.value == "unsupported" for item in results))
        self.assertTrue(any("missing required_inputs" in failure for failure in failures))

    def test_inferred_field_requires_rationale_and_evidence(self):
        packet = self._base_packet()
        packet["field_support_annotations"][0]["rationale"] = None
        results, failures = run_deterministic_checks(packet)
        self.assertTrue(any(item.category.value == "INFERENCE" and item.status.value == "unsupported" for item in results))
        self.assertTrue(any("incomplete" in failure for failure in failures))

    def test_synthetic_negative_cases_detected(self):
        fixture_path = Path("tests/engineering_knowledge_verifier/fixtures/synthetic_negative_cases.json")
        specs = json.loads(fixture_path.read_text(encoding="utf-8"))
        base_packets = {packet.source_builder_packet_id: model_to_dict(packet) for packet in build_verifier_packets()}
        for spec in specs:
            packet = _apply_case_spec(base_packets[spec["base_builder_packet_id"]], spec)
            results, _ = run_deterministic_checks(packet)
            self.assertTrue(
                any(item.category.value == spec["expected_category"] and item.status.value == spec["expected_status"] for item in results),
                spec["case_id"],
            )


if __name__ == "__main__":
    unittest.main()
