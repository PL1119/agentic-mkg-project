import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_promotion.approval_policy import validate_decision_semantics
from src.engineering_knowledge_promotion.decision_models import build_promotion_decision
from src.engineering_knowledge_promotion.proposal_loader import load_real_proposal_bundles


class ApprovalPolicyTests(unittest.TestCase):
    def test_missing_reviewer_is_rejected(self):
        bundle = load_real_proposal_bundles()[0]
        decision = build_promotion_decision(
            proposal_id=bundle["proposal_id"],
            record_id=bundle["record_id"],
            reviewer="",
            reviewer_role="PI",
            decision="APPROVE",
            rationale="Test decision",
            source_controller_decision_id=bundle["controller_decision_id"],
        )

        errors = validate_decision_semantics(model_to_dict(decision), bundle=bundle)
        self.assertTrue(any("reviewer is required" in item for item in errors))

    def test_real_bundle_cannot_be_auto_approved_with_blocking_gaps(self):
        bundle = load_real_proposal_bundles()[0]
        decision = build_promotion_decision(
            proposal_id=bundle["proposal_id"],
            record_id=bundle["record_id"],
            reviewer="pi@example.org",
            reviewer_role="PI",
            decision="APPROVE",
            rationale="Attempted approval",
            source_controller_decision_id=bundle["controller_decision_id"],
        )

        errors = validate_decision_semantics(model_to_dict(decision), bundle=bundle)
        self.assertTrue(any("cannot bypass blocking gaps" in item for item in errors))
