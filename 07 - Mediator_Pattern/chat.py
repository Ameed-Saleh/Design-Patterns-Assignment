class ChatMediator:
    def __init__(self) -> None:
        self._users: dict[str, ChatUser] = {}

    def join(self, name: str) -> "ChatUser":
        if name in self._users:
            raise ValueError(f"{name} is already in the chat")

        user = ChatUser(name, self)
        self._users[name] = user
        return user

    def send_private(self, sender: str, recipient: str, message: str) -> None:
        user = self._users.get(recipient)
        if user is None:
            raise ValueError(f"{recipient} is not in the chat")
        user.receive(sender, message)

    def send_to_room(self, sender: str, message: str) -> None:
        for name, user in self._users.items():
            if name != sender:
                user.receive(sender, message)


class ChatUser:
    def __init__(self, name: str, mediator: ChatMediator) -> None:
        self._name = name
        self._mediator = mediator

    def send_private(self, recipient: str, message: str) -> None:
        self._mediator.send_private(self._name, recipient, message)

    def send_to_room(self, message: str) -> None:
        self._mediator.send_to_room(self._name, message)

    def receive(self, sender: str, message: str) -> None:
        print(f"{self._name} received from {sender}: {message}")
