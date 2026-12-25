from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def search_in_file(file_path: str, search_text: str) -> list[tuple[int, str]]:
    """Return line numbers and contents of matching lines in one file."""
    matches = []

    try:
        with Path(file_path).open("r", encoding="utf-8", errors="replace") as file:
            for line_number, line in enumerate(file, start=1):
                if search_text in line:
                    matches.append((line_number, line.rstrip("\\n")))
    except OSError as error:
        print(f"Could not read {file_path}: {error}")

    return matches


def search_in_files(
    file_paths: list[str],
    search_text: str,
    max_workers: int = 4,
) -> dict[str, list[tuple[int, str]]]:
    """Search for text in several files concurrently."""
    if not search_text:
        raise ValueError("search_text must not be empty.")
    if max_workers <= 0:
        raise ValueError("max_workers must be positive.")

    results = {}

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(search_in_file, file_path, search_text): file_path
            for file_path in file_paths
        }

        for future, file_path in futures.items():
            results[file_path] = future.result()

    return results


if __name__ == "__main__":
    paths = ["documents/first.txt", "documents/second.txt"]
    found = search_in_files(paths, "Python")

    for file_path, matches in found.items():
        print(f"\\n{file_path}:")
        for line_number, line in matches:
            print(f"{line_number}: {line}")
