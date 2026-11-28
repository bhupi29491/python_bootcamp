import unittest

from chat_system import ChatRoom, User


class ChatRoomTests(unittest.TestCase):
    def setUp(self) -> None:
        self.room = ChatRoom("Study Group")
        self.alex = User("Alex")

    def test_user_can_join_and_leave(self) -> None:
        self.room.join(self.alex)
        self.assertEqual(self.room.members, (self.alex,))

        self.room.leave(self.alex)
        self.assertEqual(self.room.members, ())

    def test_duplicate_membership_is_rejected(self) -> None:
        self.room.join(self.alex)

        with self.assertRaises(ValueError):
            self.room.join(self.alex)

    def test_member_can_send_message_and_message_is_in_history(self) -> None:
        self.room.join(self.alex)

        message = self.room.send_message(self.alex, "  Hello, everyone!  ")

        self.assertEqual(message.content, "Hello, everyone!")
        self.assertIs(message.sender, self.alex)
        self.assertEqual(self.room.view_history(), (message,))

    def test_non_member_cannot_send_message(self) -> None:
        with self.assertRaises(ValueError):
            self.room.send_message(self.alex, "Hello")

    def test_empty_message_is_rejected(self) -> None:
        self.room.join(self.alex)

        with self.assertRaises(ValueError):
            self.room.send_message(self.alex, "  ")

    def test_history_is_a_snapshot(self) -> None:
        self.room.join(self.alex)
        history = self.room.view_history()
        self.room.send_message(self.alex, "First message")

        self.assertEqual(history, ())
        self.assertEqual(len(self.room.view_history()), 1)


if __name__ == "__main__":
    unittest.main()
