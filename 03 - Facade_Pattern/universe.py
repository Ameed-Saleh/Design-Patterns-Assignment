from car import Car
from car_proxy import CarProxy


class Universe:
    def __init__(self, fuel: int) -> None:
        self._car = Car(fuel)

    def get_car_controls(self) -> CarProxy:
        return CarProxy(self._car)
