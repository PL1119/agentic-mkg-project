import unittest

from app.streamlit_engineering import ensure_phase3_session_state


class SessionStateTests(unittest.TestCase):
    def test_switching_modes_preserves_separate_state(self):
        session_state = {}
        ensure_phase3_session_state(session_state)
        session_state["legacy_state"]["latest_query"] = "legacy query"
        session_state["governed_state"]["latest_query"] = "governed query"
        session_state["legacy_state"]["artifact_paths"] = {"retrieval_json": "outputs/retrieval/legacy.json"}
        session_state["governed_state"]["artifact_paths"] = {"answer_path": "outputs/grounded_engineering_answer/tmp.json"}

        self.assertEqual("legacy query", session_state["legacy_state"]["latest_query"])
        self.assertEqual("governed query", session_state["governed_state"]["latest_query"])
        self.assertNotEqual(session_state["legacy_state"]["artifact_paths"], session_state["governed_state"]["artifact_paths"])

    def test_governed_state_initializes_form_and_diagnostics_slots(self):
        session_state = {}
        ensure_phase3_session_state(session_state)
        self.assertIn("form_inputs", session_state["governed_state"])
        self.assertIsNone(session_state["governed_state"]["developer_diagnostics"])
