from abc import ABC, abstractmethod

from log_level import LogLevel


class LogHandler(ABC):
    def __init__(
        self, minimum_level: LogLevel, next_handler: "LogHandler | None" = None
    ) -> None:
        self._minimum_level = minimum_level
        self._next_handler = next_handler

    def log(self, level: LogLevel, message: str) -> None:
        if level >= self._minimum_level:
            self.write(level, message)

        # One message can be handled by several parts of the chain.
        if self._next_handler is not None:
            self._next_handler.log(level, message)

    @abstractmethod
    def write(self, level: LogLevel, message: str) -> None:
        ...
