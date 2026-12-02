from collections import Counter

from power_factory import PowerFactory


def main() -> None:
    factory = PowerFactory()
    pairs = [(2, 3), (3, 2), (2, 3), (5, 2)] * 250
    numbers = [factory.get_power(base, exponent) for base, exponent in pairs]
    counts = Counter(numbers)

    print(f"List entries: {len(numbers)}")
    print(f"Unique base and exponent pairs: {len(counts)}")
    print(f"Entries 0 and 2 share the same object: {numbers[0] is numbers[2]}")

    print("\nOccurrences by power:")
    for power, count in counts.items():
        print(f"{power.base}^{power.exponent} = {power.value()}, appears {count} times")


if __name__ == "__main__":
    main()
