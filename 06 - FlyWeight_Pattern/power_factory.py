from dataclasses import dataclass


@dataclass(frozen=True)
class Power:
    base: int
    exponent: int

    def value(self) -> int | float:
        return self.base ** self.exponent


class PowerFactory:
    def __init__(self) -> None:
        self._powers: dict[tuple[int, int], Power] = {}

    def get_power(self, base: int, exponent: int) -> Power:
        key = (base, exponent)
        if key not in self._powers:
            self._powers[key] = Power(base, exponent)
        return self._powers[key]
