from concurrent.futures import ProcessPoolExecutor
from math import prod


def calculate_product(numbers: tuple[int, int]) -> int:
    """Calculate the product of all integers in an inclusive range."""
    start, end = numbers
    return prod(range(start, end + 1))


def split_range(number: int, parts: int) -> list[tuple[int, int]]:
    """Divide the range from 1 to number into balanced ranges."""
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("number must be an integer.")
    if number < 0:
        raise ValueError("number cannot be negative.")
    if not isinstance(parts, int) or isinstance(parts, bool):
        raise TypeError("parts must be an integer.")
    if parts <= 0:
        raise ValueError("parts must be positive.")
    if number == 0:
        return []

    parts = min(parts, number)
    base_size, remainder = divmod(number, parts)
    ranges = []
    start = 1

    for index in range(parts):
        size = base_size + (1 if index < remainder else 0)
        end = start + size - 1
        ranges.append((start, end))
        start = end + 1

    return ranges


def parallel_factorial(number: int, parts: int = 4) -> int:
    """Calculate a factorial by multiplying partial products in processes."""
    if number == 0:
        return 1

    ranges = split_range(number, parts)

    with ProcessPoolExecutor(max_workers=len(ranges)) as executor:
        partial_products = list(executor.map(calculate_product, ranges))

    return prod(partial_products)


if __name__ == "__main__":
    number = 100
    print(f"{number}! =", parallel_factorial(number))
