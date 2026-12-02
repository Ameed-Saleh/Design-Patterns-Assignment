from array_processor import ArrayProcessor
from double_strategy import DoubleStrategy
from sort_strategy import SortStrategy
from statistics_strategy import StatisticsStrategy


def main() -> None:
    numbers = [4, -3, 0, 7, -2]
    processor = ArrayProcessor(StatisticsStrategy())
    separator = "=" * 36

    print(f"\nOriginal array: {numbers}")
    print(f"\n{separator}\nArray statistics\n{separator}")
    print(f"the statistics are: {processor.run(numbers)}")

    processor.set_strategy(SortStrategy())
    sorted_numbers = processor.run(numbers)
    print(f"\n{separator}\nSort in ascending order\n{separator}")
    print(f"Sorted array: {sorted_numbers}")

    processor.set_strategy(DoubleStrategy())
    doubled_numbers = processor.run(sorted_numbers)
    print(f"\n{separator}\nMultiply each number by two\n{separator}")
    print(f"Sorted and doubled: {doubled_numbers}\n")


if __name__ == "__main__":
    main()
