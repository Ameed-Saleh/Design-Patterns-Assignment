from chat import ChatMediator


def main() -> None:
    chat = ChatMediator()
    alice = chat.join("Alice")
    bob = chat.join("Bob")
    chat.join("Carol")

    print("Private message")
    alice.send_private("Bob", "Can you send me the notes?")

    print("\nRoom message")
    bob.send_to_room("The notes are ready.")


if __name__ == "__main__":
    main()
