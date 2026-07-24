import unittest

from src.engineering_implementer.intent_analysis import classify_intent


class IntentAnalysisTests(unittest.TestCase):
    def test_measurement_request_is_not_prediction(self):
        intent = classify_intent("How can recoil pressure be measured?", {"requested_task_type": "engineering_question"})
        self.assertEqual("measurement", intent.primary_intent)
        self.assertTrue(intent.measurement_requested)
        self.assertFalse(intent.prediction_requested)

    def test_missing_input_request_is_detected(self):
        intent = classify_intent(
            "What inputs are required to predict recoil pressure?",
            {"requested_task_type": "identify_missing_inputs"},
        )
        self.assertEqual("required_input_identification", intent.primary_intent)

    def test_comparison_request_is_detected(self):
        intent = classify_intent("How would I compare two heat-source models?", {"requested_task_type": "compare_models"})
        self.assertEqual("model_comparison", intent.primary_intent)
