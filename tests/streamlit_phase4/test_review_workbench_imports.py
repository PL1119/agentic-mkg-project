import unittest


class ReviewWorkbenchImportTests(unittest.TestCase):
    def test_candidate_accepts_new_human_decision_imports_from_production_module(self):
        from src.engineering_knowledge_approval.review_workbench import candidate_accepts_new_human_decision

        self.assertTrue(callable(candidate_accepts_new_human_decision))

    def test_streamlit_review_workbench_imports_production_module(self):
        import app.streamlit_review_workbench as module

        self.assertTrue(hasattr(module, "_candidate_accepts_new_human_decision"))
        self.assertTrue(callable(module._candidate_accepts_new_human_decision))

    def test_streamlit_app_imports(self):
        import app.streamlit_app as module

        self.assertTrue(hasattr(module, "main"))


if __name__ == "__main__":
    unittest.main()
