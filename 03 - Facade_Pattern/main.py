from car import Car
from universe import Universe


def main() -> None:
    separator = "=" * 48
    print(f"{separator}\nTurning in place with CarProxy\n{separator}\n")
    universe = Universe(fuel=10)
    controls = universe.get_car_controls()

    controls.show_fuel()
    controls.show_location()

    print("\nTurn right")
    controls.turn_right()
    controls.show_location()

    print("\nTurn left")
    controls.turn_left()
    controls.show_location()
    controls.show_fuel()

    print(f"\n\n{separator}\nDriving one step in each direction with Car\n{separator}\n")
    car = Car(fuel=10)

    print("Drive North")
    car.move_forward()
    car.show_location()
    car.show_fuel()

    for direction in ("East", "South", "West"):
        print(f"\nTurn right and drive {direction}")
        car.turn_right()
        car.move_forward()
        car.show_location()
        car.show_fuel()


if __name__ == "__main__":
    main()
