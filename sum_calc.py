from multiprocessing import Pool, cpu_count


def split_array(numbers: list[int], parts: int) -> list[list[int]]:
    """Divide a list into up to parts balanced chunks."""
    if not isinstance(parts, int) or isinstance(parts, bool):
        raise TypeError("parts must be an integer.")
    if parts <= 0:
        raise ValueError("parts must be positive.")

    base_size, remainder = divmod(len(numbers), parts)
    chunks = []
    start = 0

    for index in range(parts):
        chunk_size = base_size + (1 if index < remainder else 0)
        if chunk_size == 0:
            break
        chunks.append(numbers[start:start + chunk_size])
        start += chunk_size

    return chunks


def calculate_sum(numbers: list[int]) -> int:
    """Calculate the sum of one chunk."""
    return sum(numbers)


def parallel_sum(numbers: list[int], parts: int | None = None) -> int:
    """Calculate the sum of a list using multiple processes."""
    if not numbers:
        return 0

    if parts is None:
        parts = min(cpu_count(), len(numbers))

    chunks = split_array(numbers, parts)

    with Pool(processes=len(chunks)) as pool:
        partial_sums = pool.map(calculate_sum, chunks)

    return sum(partial_sums)


if __name__ == "__main__":
    numbers = list(range(1, 1_000_001))
    print("Total:", parallel_sum(numbers))
