import unittest

from src.engineering_knowledge_approval.packet_builder import build_human_approval_packet, load_real_candidate_context


class ApprovalPacketBuilderTests(unittest.TestCase):
    def test_real_packet_contains_required_references_and_blocking_gaps(self):
        packet = build_human_approval_packet(load_real_candidate_context())
        self.assertEqual("Temperature-dependent recoil pressure", packet["candidate_name"])
        self.assertIn("units", packet["unresolved_fields"])
        self.assertTrue(packet["builder_proposal_reference"]["proposal_id"])
        self.assertTrue(packet["prior_controller_decision_reference"]["controller_decision_id"])
        self.assertIn("implementation_procedure", packet["content_support"]["buckets"]["inferred"])
        self.assertTrue(packet["implementation_verification_reference"])
