"""Core classes for a small in-memory chat system."""

from dataclasses import dataclass
from datetime import datetime


class User:
    """A participant identified by a username."""

    def __init__(self, username: str) -> None:
        username = username.strip()
        if not username:
            raise ValueError("Username cannot be empty.")
        self.username = username

    def __str__(self) -> str:
        return self.username


@dataclass(frozen=True)
class Message:
    """A message sent by a user to a chat room."""

    sender: User
    content: str
    sent_at: datetime

    def __str__(self) -> str:
        return f"[{self.sent_at:%Y-%m-%d %H:%M:%S}] {self.sender}: {self.content}"


class ChatRoom:
    """Manage room membership and the room's message history."""

    def __init__(self, name: str) -> None:
        name = name.strip()
        if not name:
            raise ValueError("Chat room name cannot be empty.")
        self.name = name
        self._members: dict[str, User] = {}
        self._messages: list[Message] = []

    @property
    def members(self) -> tuple[User, ...]:
        """Return the users currently in the room."""
        return tuple(self._members.values())

    def join(self, user: User) -> None:
        """Add a user to the room."""
        if user.username in self._members:
            raise ValueError(f"{user.username} is already in {self.name}.")
        self._members[user.username] = user

    def leave(self, user: User) -> None:
        """Remove a user from the room."""
        if user.username not in self._members:
            raise ValueError(f"{user.username} is not in {self.name}.")
        del self._members[user.username]

    def send_message(self, user: User, content: str) -> Message:
        """Send a non-empty message from a current room member."""
        if self._members.get(user.username) is not user:
            raise ValueError(f"{user.username} must join {self.name} before sending messages.")
        content = content.strip()
        if not content:
            raise ValueError("Message cannot be empty.")

        message = Message(sender=user, content=content, sent_at=datetime.now())
        self._messages.append(message)
        return message

    def view_history(self) -> tuple[Message, ...]:
        """Return a snapshot of the room's message history."""
        return tuple(self._messages)
