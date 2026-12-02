from workout import CyclingWorkout, RunningWorkout, StrengthWorkout


def main() -> None:
    print(f"\nRunning workout")
    RunningWorkout().run()

    print(f"\nStrength workout")
    StrengthWorkout().run()

    print(f"\nCycling workout")
    CyclingWorkout().run()


if __name__ == "__main__":
    main()
