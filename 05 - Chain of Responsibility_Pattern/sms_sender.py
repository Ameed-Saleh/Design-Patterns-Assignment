class SmsSender:
    def send(self, recipient: str, message: str) -> None:
        print(f"[SMS simulation to {recipient}] {message}")
