import unittest

from src.research_chat import build_message, conversation_from_dict, conversation_to_dict, create_conversation
from src.research_chat.conversation import append_message


class ResearchConversationTests(unittest.TestCase):
    def test_each_new_conversation_gets_a_unique_stable_id(self):
        first = create_conversation("GOVERNED_ENGINEERING")
        second = create_conversation("GOVERNED_ENGINEERING")
        self.assertNotEqual(first.conversation_id, second.conversation_id)
        self.assertEqual(first.conversation_id, first.conversation_id)

    def test_new_conversation_starts_empty(self):
        conversation = create_conversation("GOVERNED_ENGINEERING")
        self.assertEqual([], conversation.messages)

    def test_each_message_gets_unique_id_and_round_trip_preserves_it(self):
        conversation = create_conversation("GOVERNED_ENGINEERING")
        first = append_message(
            conversation,
            build_message(conversation, role="user", content="How should recoil pressure be modeled in LPBF?", message_type="user_query"),
        )
        second = append_message(
            conversation,
            build_message(conversation, role="assistant", content="No approved knowledge is available yet.", message_type="abstention"),
        )
        self.assertNotEqual(first.message_id, second.message_id)

        restored = conversation_from_dict(conversation_to_dict(conversation))
        self.assertEqual(first.message_id, restored.messages[0].message_id)
        self.assertEqual(second.message_id, restored.messages[1].message_id)


if __name__ == "__main__":
    unittest.main()
