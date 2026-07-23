import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_controller import (
    GraphAction,
    build_controller_packets,
    evaluate_controller_packet,
    validate_controller_decision_document,
)


class ControllerRuleTests(unittest.TestCase):
    def _base_packet(self):
        return model_to_dict(build_controller_packets()[0])

    def test_real_phase3a3_packet_holds_for_more_evidence(self):
        decision = model_to_dict(evaluate_controller_packet(self._base_packet()))
        self.assertEqual(GraphAction.HOLD_FOR_MORE_EVIDENCE.value, decision["action"])
        self.assertEqual([], validate_controller_decision_document(decision))

    def test_fully_supported_verified_packet_can_be_accepted(self):
        packet = self._base_packet()
        packet["verification_result"]["recommended_lifecycle_status"] = "verified"
        packet["requested_revisions"] = []
        for item in packet["verification_result"]["category_results"]:
            item["status"] = "supported"
            item["severity"] = "informational"
            item["required_follow_up"] = []
        decision = model_to_dict(evaluate_controller_packet(packet))
        self.assertEqual(GraphAction.ACCEPT.value, decision["action"])

    def test_supported_with_limitations_requests_revision(self):
        packet = self._base_packet()
        packet["verification_result"]["recommended_lifecycle_status"] = "verified_with_limitations"
        for item in packet["verification_result"]["category_results"]:
            item["status"] = "supported"
            item["severity"] = "informational"
            item["required_follow_up"] = []
        packet["verification_result"]["category_results"][0]["status"] = "supported_with_limitations"
        packet["requested_revisions"] = ["Clarify operating limitations."]
        decision = model_to_dict(evaluate_controller_packet(packet))
        self.assertEqual(GraphAction.REQUEST_REVISION.value, decision["action"])

    def test_missing_provenance_rejects(self):
        packet = self._base_packet()
        packet["traceability"]["provenance"]["source_file"] = None
        decision = model_to_dict(evaluate_controller_packet(packet))
        self.assertEqual(GraphAction.REJECT.value, decision["action"])

    def test_contradicted_finding_rejects(self):
        packet = self._base_packet()
        packet["verification_result"]["recommended_lifecycle_status"] = "contested"
        packet["verification_result"]["category_results"][0]["status"] = "contradicted"
        packet["verification_result"]["category_results"][0]["severity"] = "major"
        decision = model_to_dict(evaluate_controller_packet(packet))
        self.assertEqual(GraphAction.REJECT.value, decision["action"])


if __name__ == "__main__":
    unittest.main()
