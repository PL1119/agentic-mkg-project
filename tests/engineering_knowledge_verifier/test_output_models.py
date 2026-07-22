import unittest

from src.engineering_knowledge_verifier import CategoryStatus, RecommendedLifecycleStatus, Severity, VerificationCategory


class OutputModelTests(unittest.TestCase):
    def test_category_result_enum_validation(self):
        self.assertEqual("TRANSCRIPTION", VerificationCategory.TRANSCRIPTION.value)
        self.assertEqual("supported", CategoryStatus.SUPPORTED.value)

    def test_severity_validation(self):
        self.assertEqual("critical", Severity.CRITICAL.value)
        self.assertEqual("under_review", RecommendedLifecycleStatus.UNDER_REVIEW.value)


if __name__ == "__main__":
    unittest.main()
