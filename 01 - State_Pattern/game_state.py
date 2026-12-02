from abc import ABC, abstractmethod


class GameState(ABC):
    def __init__(self, name):
        self._name: str = name

    @property
    def name(self) -> str:
        return self._name

    @abstractmethod
    def start(self, game) -> "GameState":
        ...

    @abstractmethod
    def take_hit(self, game, damage: int) -> "GameState":
        ...

    @abstractmethod
    def complete_level(self, game) -> "GameState":
        ...

    def __str__(self) -> str:
        return self._name
