import unittest

from src.grounded_engineering_answer.applicability_summary import build_applicability_summary

from tests.grounded_engineering_answer.helpers import load_result


class ApplicabilitySummaryTests(unittest.TestCase):
    def test_applicability_summary_preserves_insufficiency(self):
        result = load_result("synthetic_mode_pressure_equation")
        bundle = result["support_bundles"][0]
        summary = build_applicability_summary(bundle, "INSUFFICIENT_INFORMATION")
        self.assertEqual("insufficient_information", summary["overall_applicability"])

    def test_explicit_material_incompatibility_query_has_no_selected_bundle(self):
        result = load_result("synthetic_mode_incompatible_material")
        self.assertEqual(0, result["eligible_candidate_count"])
