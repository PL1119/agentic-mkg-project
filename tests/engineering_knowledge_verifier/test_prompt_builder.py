import unittest

from src.engineering_knowledge import model_to_dict
from src.engineering_knowledge_verifier import build_verifier_packets, build_verifier_prompt_bundle


class PromptBuilderTests(unittest.TestCase):
    def test_prompt_contains_scientific_conservatism_rules(self):
        bundle = build_verifier_prompt_bundle(model_to_dict(build_verifier_packets()[0]))
        self.assertIn("Prefer scientific conservatism over completeness.", bundle["system_prompt"])
        self.assertIn("Treat direct claims and inferred claims differently.", bundle["task_prompt"])

    def test_prompt_distinguishes_absence_of_evidence_from_invalidity(self):
        bundle = build_verifier_prompt_bundle(model_to_dict(build_verifier_packets()[0]))
        self.assertIn("Distinguish absence of evidence from evidence of invalidity.", bundle["system_prompt"])

    def test_prompt_forbids_invention_of_ranges_units_or_materials(self):
        bundle = build_verifier_prompt_bundle(model_to_dict(build_verifier_packets()[0]))
        self.assertIn("Never invent ranges, units, materials, assumptions, boundary conditions, or failure conditions.", bundle["system_prompt"])


if __name__ == "__main__":
    unittest.main()
