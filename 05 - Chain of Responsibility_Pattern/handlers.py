from pathlib import Path
from typing import override

from log_handler import LogHandler
from log_level import LogLevel
from sms_sender import SmsSender


class ConsoleHandler(LogHandler):
    def __init__(self, next_handler: LogHandler | None = None) -> None:
        super().__init__(LogLevel.ERROR, next_handler)

    @override
    def write(self, level: LogLevel, message: str) -> None:
        print(f"[{level.name}] {message}")


class FileHandler(LogHandler):
    def __init__(self, path: Path, next_handler: LogHandler | None = None) -> None:
        super().__init__(LogLevel.ERROR, next_handler)
        self._path = path

    @override
    def write(self, level: LogLevel, message: str) -> None:
        with self._path.open("a", encoding="utf-8") as log_file:
            log_file.write(f"[{level.name}] {message}\n")


class SmsHandler(LogHandler):
    def __init__(self, sender: SmsSender, recipient: str) -> None:
        super().__init__(LogLevel.FATAL)
        self._sender = sender
        self._recipient = recipient

    @override
    def write(self, level: LogLevel, message: str) -> None:
        self._sender.send(self._recipient, f"[{level.name}] {message}")
