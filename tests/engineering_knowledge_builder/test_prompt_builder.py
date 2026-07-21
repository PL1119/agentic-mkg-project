import unittest

from src.engineering_knowledge_builder import build_builder_prompt_bundle, build_pilot_packets


class PromptBuilderTests(unittest.TestCase):
    def test_prompt_contains_required_evidence_rules(self):
        bundle = build_builder_prompt_bundle(build_pilot_packets()[0])
        self.assertIn("Preserve exact paper, page, section, chunk, and artifact provenance.", bundle["system_prompt"])
        self.assertIn("Keep direct evidence and inferred knowledge clearly separated.", bundle["task_prompt"])

    def test_prompt_forbids_unsupported_scientific_invention(self):
        bundle = build_builder_prompt_bundle(build_pilot_packets()[0])
        self.assertIn("Never invent units, applicability ranges, materials, boundary conditions, invalidity conditions, or failure regimes.", bundle["system_prompt"])
        self.assertIn("Leave unsupported fields absent or unknown.", bundle["task_prompt"])


if __name__ == "__main__":
    unittest.main()
