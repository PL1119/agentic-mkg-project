import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_promotion.decision_models import build_promotion_decision
from src.engineering_knowledge_promotion.validation import validate_promotion_decision_document


class ValidationTests(unittest.TestCase):
    def test_decision_schema_accepts_valid_document(self):
        document = build_promotion_decision(
            proposal_id="proposal_1",
            record_id="record_1",
            reviewer="pi@example.org",
            reviewer_role="PI",
            decision="HOLD_FOR_MORE_EVIDENCE",
            rationale="Needs more evidence.",
            source_controller_decision_id="controller_1",
        )

        self.assertEqual(validate_promotion_decision_document(model_to_dict(document)), [])

    def test_decision_schema_rejects_missing_required_field(self):
        document = {"proposal_id": "proposal_1"}

        errors = validate_promotion_decision_document(document)
        self.assertTrue(errors)
