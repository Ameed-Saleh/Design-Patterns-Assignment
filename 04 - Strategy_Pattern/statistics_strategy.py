from typing import override

from array_strategy import ArrayStrategy


class StatisticsStrategy(ArrayStrategy):
    @override
    def execute(self, numbers: list[int]) -> dict[str, int | float | None]:
        size = len(numbers)
        average = sum(numbers) / size if size else None

        return {
            "size": size,
            "average": average,
            "positive_count": sum(number > 0 for number in numbers),
            "negative_count": sum(number < 0 for number in numbers),
        }
