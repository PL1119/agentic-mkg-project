import tempfile
import unittest
from pathlib import Path

from app.streamlit_engineering import create_new_governed_conversation, execute_governed_chat_turn
from src.grounded_engineering_answer.constants import OUTCOME_NO_APPROVED_KNOWLEDGE
from src.research_chat.serialization import conversation_from_dict


class GovernedChatFlowTests(unittest.TestCase):
    def test_chat_turn_preserves_raw_message_and_renders_governed_abstention(self):
        conversation = conversation_from_dict(create_new_governed_conversation())
        with tempfile.TemporaryDirectory() as tmp:
            turn = execute_governed_chat_turn(
                conversation=conversation,
                user_message_text="How should recoil pressure be modeled in LPBF?",
                advanced_context={"show_pending_knowledge": True},
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=Path(tmp) / "retrieval",
                answer_output_root=Path(tmp) / "answers",
                transparency_output_root=Path(tmp) / "transparency",
            )
        self.assertEqual(OUTCOME_NO_APPROVED_KNOWLEDGE, turn["execution"]["answer"]["outcome"])
        self.assertEqual("How should recoil pressure be modeled in LPBF?", turn["execution"]["answer"]["original_user_query"])
        self.assertEqual("abstention", turn["assistant_message"].message_type)
        self.assertEqual("How should recoil pressure be modeled in LPBF?", turn["assistant_message"].metadata["raw_user_message"])
        self.assertEqual(2, len(turn["conversation"].messages))

    def test_follow_up_uses_inherited_subject_but_keeps_new_raw_message(self):
        conversation = conversation_from_dict(create_new_governed_conversation())
        with tempfile.TemporaryDirectory() as tmp:
            execute_governed_chat_turn(
                conversation=conversation,
                user_message_text="How should recoil pressure be modeled in LPBF?",
                advanced_context={"show_pending_knowledge": True},
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=Path(tmp) / "retrieval_a",
                answer_output_root=Path(tmp) / "answers_a",
                transparency_output_root=Path(tmp) / "transparency_a",
            )
            turn = execute_governed_chat_turn(
                conversation=conversation,
                user_message_text="What inputs does it require?",
                advanced_context={"show_pending_knowledge": True},
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=Path(tmp) / "retrieval_b",
                answer_output_root=Path(tmp) / "answers_b",
                transparency_output_root=Path(tmp) / "transparency_b",
            )
        self.assertEqual("What inputs does it require?", turn["execution"]["answer"]["original_user_query"])
        self.assertIn("Conversation subject: How should recoil pressure be modeled in LPBF?.", turn["adapter_result"].contextualized_query_text)
        self.assertEqual("NO_APPROVED_KNOWLEDGE", turn["conversation"].active_context.previous_answer_outcome)

    def test_new_chat_isolates_prior_context(self):
        first_conversation = conversation_from_dict(create_new_governed_conversation())
        with tempfile.TemporaryDirectory() as tmp:
            execute_governed_chat_turn(
                conversation=first_conversation,
                user_message_text="How should recoil pressure be modeled in LPBF?",
                advanced_context={"show_pending_knowledge": True},
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=Path(tmp) / "retrieval_a",
                answer_output_root=Path(tmp) / "answers_a",
                transparency_output_root=Path(tmp) / "transparency_a",
            )
            second_conversation = conversation_from_dict(create_new_governed_conversation())
            turn = execute_governed_chat_turn(
                conversation=second_conversation,
                user_message_text="What heat-source models are represented in the knowledge base?",
                advanced_context={"show_pending_knowledge": True},
                graph_output_root=Path("outputs/engineering_knowledge_graph"),
                retrieval_output_root=Path(tmp) / "retrieval_b",
                answer_output_root=Path(tmp) / "answers_b",
                transparency_output_root=Path(tmp) / "transparency_b",
            )
        self.assertNotIn("recoil pressure", turn["adapter_result"].contextualized_query_text.lower())
        self.assertEqual("What heat-source models are represented in the knowledge base?", turn["execution"]["answer"]["original_user_query"])


if __name__ == "__main__":
    unittest.main()
