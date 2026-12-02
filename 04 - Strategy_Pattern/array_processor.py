from array_strategy import ArrayStrategy


class ArrayProcessor:
    def __init__(self, strategy: ArrayStrategy) -> None:
        self._strategy = strategy

    def set_strategy(self, strategy: ArrayStrategy) -> None:
        self._strategy = strategy

    def run(self, numbers: list[int]) -> list[int] | dict[str, int | float | None]:
        return self._strategy.execute(numbers)
