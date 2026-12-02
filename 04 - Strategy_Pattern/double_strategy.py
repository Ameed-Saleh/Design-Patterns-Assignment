from typing import override

from array_strategy import ArrayStrategy


class DoubleStrategy(ArrayStrategy):
    @override
    def execute(self, numbers: list[int]) -> list[int]:
        return [number * 2 for number in numbers]
