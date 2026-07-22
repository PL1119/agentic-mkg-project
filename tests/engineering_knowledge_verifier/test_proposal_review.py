import hashlib
import json
import unittest
from pathlib import Path

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_verifier import build_reviewed_proposal, build_verification_result, build_verifier_packets


class ProposalReviewTests(unittest.TestCase):
    def test_reviewed_proposal_remains_non_authoritative(self):
        packet = model_to_dict(build_verifier_packets()[0])
        result = build_verification_result(packet)
        reviewed = build_reviewed_proposal(packet, result)
        self.assertFalse(reviewed.authoritative)
        self.assertEqual(packet["update_proposal"]["proposal_id"], reviewed.original_proposal_id)

    def test_original_builder_proposal_remains_byte_for_byte_unchanged(self):
        proposal_path = Path("outputs/engineering_knowledge_builder_prototype/update_proposals/proposal_ed8924b8a84b.json")
        before = hashlib.sha256(proposal_path.read_bytes()).hexdigest()
        packet = model_to_dict(build_verifier_packets()[0])
        result = build_verification_result(packet)
        _ = build_reviewed_proposal(packet, result)
        after = hashlib.sha256(proposal_path.read_bytes()).hexdigest()
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
