from car import Car


class CarProxy:
    def __init__(self, car: Car) -> None:
        self._car = car

    def turn_right(self) -> None:
        self._car.turn_right()

    def turn_left(self) -> None:
        self._car.turn_left()

    def show_fuel(self) -> None:
        self._car.show_fuel()

    def show_location(self) -> None:
        self._car.show_location()
