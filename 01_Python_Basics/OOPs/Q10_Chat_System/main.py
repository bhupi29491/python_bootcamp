"""Interactive console application for the Q10 OOP chat system."""

from chat_system import ChatRoom, User


def main() -> None:
    room_name = input("Enter a chat room name: ").strip()
    try:
        room = ChatRoom(room_name)
    except ValueError as error:
        print(error)
        return

    print(f"\nWelcome to {room.name}!")
    while True:
        print(
            "\n1. Join chatroom"
            "\n2. Leave chatroom"
            "\n3. Send message"
            "\n4. View chat history"
            "\n5. View members"
            "\n0. Exit"
        )
        choice = input("Choose an option: ").strip()

        if choice == "1":
            username = input("Enter your username: ")
            try:
                room.join(User(username))
                print(f"{username.strip()} joined {room.name}.")
            except ValueError as error:
                print(error)
        elif choice == "2":
            username = input("Enter your username: ").strip()
            user = next((member for member in room.members if member.username == username), None)
            if user is None:
                print(f"{username} is not in {room.name}.")
                continue
            room.leave(user)
            print(f"{username} left {room.name}.")
        elif choice == "3":
            username = input("Enter your username: ").strip()
            user = next((member for member in room.members if member.username == username), None)
            if user is None:
                print(f"{username} must join {room.name} before sending messages.")
                continue
            content = input("Enter your message: ")
            try:
                message = room.send_message(user, content)
                print(f"Message sent: {message}")
            except ValueError as error:
                print(error)
        elif choice == "4":
            history = room.view_history()
            if not history:
                print("No messages yet.")
            else:
                print(f"\n--- {room.name} chat history ---")
                for message in history:
                    print(message)
        elif choice == "5":
            members = room.members
            print("Members: " + (", ".join(map(str, members)) if members else "No users have joined."))
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose from the menu.")


if __name__ == "__main__":
    main()
