class Car:
    DIRECTIONS = ("North", "East", "South", "West")
    STEPS = ((0, 1), (1, 0), (0, -1), (-1, 0))

    def __init__(self, fuel: int) -> None:
        if fuel < 0:
            raise ValueError("Fuel cannot be negative. Please refuel the car.")
        self._fuel = fuel
        self._x = 0
        self._y = 0
        self._heading = 0

    def turn_right(self) -> None:
        self._heading = (self._heading + 1) % len(self.DIRECTIONS)

    def turn_left(self) -> None:
        self._heading = (self._heading - 1) % len(self.DIRECTIONS)

    def show_fuel(self) -> None:
        print(f"Fuel: {self._fuel}")

    def show_location(self) -> None:
        print(f"Location: ({self._x}, {self._y}), facing {self.DIRECTIONS[self._heading]}")

    def move_forward(self) -> None:
        if self._fuel == 0:
            raise ValueError("The car is out of fuel")
        dx, dy = self.STEPS[self._heading]
        self._x += dx
        self._y += dy
        self._fuel -= 1
