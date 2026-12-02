from typing import override

from array_strategy import ArrayStrategy


class SortStrategy(ArrayStrategy):
    @override
    def execute(self, numbers: list[int]) -> list[int]:
        return sorted(numbers)
