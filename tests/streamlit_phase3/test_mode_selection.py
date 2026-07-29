import unittest

from app.streamlit_components.mode_selector import DEFAULT_MODE, GOVERNED_ENGINEERING_MODE, HUMAN_REVIEW_WORKBENCH_MODE, LEGACY_MKG_MODE, mode_description
from app.streamlit_review_workbench import default_review_workbench_state
from app.streamlit_engineering import ensure_phase3_session_state, run_mode_execution


class ModeSelectionTests(unittest.TestCase):
    def test_legacy_mode_is_default(self):
        session_state = {}
        ensure_phase3_session_state(session_state)
        self.assertEqual(DEFAULT_MODE, session_state["active_mode"])
        self.assertEqual(LEGACY_MKG_MODE, session_state["active_mode"])

    def test_mode_selector_persists_in_session_state(self):
        session_state = {}
        ensure_phase3_session_state(session_state)
        session_state["active_mode"] = GOVERNED_ENGINEERING_MODE
        ensure_phase3_session_state(session_state)
        self.assertEqual(GOVERNED_ENGINEERING_MODE, session_state["active_mode"])

    def test_mode_descriptions_are_available(self):
        self.assertIn("TF-IDF", mode_description(LEGACY_MKG_MODE))
        self.assertIn("Controller-approved", mode_description(GOVERNED_ENGINEERING_MODE))
        self.assertIn("human reviewer", mode_description(HUMAN_REVIEW_WORKBENCH_MODE))

    def test_legacy_mode_calls_only_legacy_runner(self):
        calls = {"legacy": 0, "governed": 0}

        def legacy_runner(query, top_k):
            calls["legacy"] += 1
            return query, top_k

        def governed_runner(_form_state):
            calls["governed"] += 1
            return None

        result = run_mode_execution(
            LEGACY_MKG_MODE,
            legacy_query="How is recoil pressure modeled?",
            top_k=5,
            legacy_runner=legacy_runner,
            governed_runner=governed_runner,
        )
        self.assertEqual(("How is recoil pressure modeled?", 5), result)
        self.assertEqual({"legacy": 1, "governed": 0}, calls)

    def test_governed_mode_calls_only_governed_runner(self):
        calls = {"legacy": 0, "governed": 0}

        def legacy_runner(query, top_k):
            calls["legacy"] += 1
            return query, top_k

        def governed_runner(form_state):
            calls["governed"] += 1
            return form_state

        result = run_mode_execution(
            GOVERNED_ENGINEERING_MODE,
            governed_form_state={"question": "When should this equation not be used?"},
            legacy_runner=legacy_runner,
            governed_runner=governed_runner,
        )
        self.assertEqual({"question": "When should this equation not be used?"}, result)
        self.assertEqual({"legacy": 0, "governed": 1}, calls)

    def test_review_workbench_mode_calls_only_workbench_runner(self):
        calls = {"legacy": 0, "governed": 0, "workbench": 0}

        def legacy_runner(query, top_k):
            calls["legacy"] += 1
            return query, top_k

        def governed_runner(form_state):
            calls["governed"] += 1
            return form_state

        def review_workbench_runner():
            calls["workbench"] += 1
            return "workbench"

        result = run_mode_execution(
            HUMAN_REVIEW_WORKBENCH_MODE,
            legacy_runner=legacy_runner,
            governed_runner=governed_runner,
            review_workbench_runner=review_workbench_runner,
        )
        self.assertEqual("workbench", result)
        self.assertEqual({"legacy": 0, "governed": 0, "workbench": 1}, calls)

    def test_review_workbench_state_is_initialized(self):
        session_state = {}
        ensure_phase3_session_state(session_state)
        self.assertIn("review_workbench_state", session_state)
        self.assertIsInstance(default_review_workbench_state(), dict)
