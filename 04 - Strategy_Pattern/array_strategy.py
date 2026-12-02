from abc import ABC, abstractmethod


class ArrayStrategy(ABC):
    @abstractmethod
    def execute(self, numbers: list[int]) -> list[int] | dict[str, int | float | None]:
        ...
