from abc import ABC, abstractmethod
from typing import final, override


class Workout(ABC):
    @final
    def run(self) -> None:
        self.change_clothes()
        self.drink_water()
        self.exercise()
        self.shower()

    def change_clothes(self) -> None:
        print("Change into workout clothes.")

    def drink_water(self) -> None:
        print("Drink water.")

    @abstractmethod
    def exercise(self) -> None:
        ...

    def shower(self) -> None:
        print("Take a shower.")


class RunningWorkout(Workout):
    @override
    def exercise(self) -> None:
        print("Run on the treadmill.")


class StrengthWorkout(Workout):
    @override
    def exercise(self) -> None:
        print("Do dumbbell squats.")


class CyclingWorkout(Workout):
    @override
    def exercise(self) -> None:
        print("Ride the stationary bike.")
