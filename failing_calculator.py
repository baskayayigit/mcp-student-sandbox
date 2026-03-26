from typing import Iterable


def average_ratios(numbers: Iterable[float]) -> float:
    values = list(numbers)
    if not values:
        raise ValueError("numbers cannot be empty")

    safe_values = [value for value in values if value != 0]
    if not safe_values:
        raise ValueError("at least one non-zero value is required")

    total = sum(100 / value for value in safe_values)
    return total / len(safe_values)


if __name__ == "__main__":
    print(average_ratios([10, 5, 0]))
