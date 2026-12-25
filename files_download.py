from pathlib import Path
from threading import Thread
import requests


def download_file(url: str, output_path: str) -> None:
    """Download one file from a URL and save it to disk."""
    try:
        response = requests.get(url, stream=True, timeout=30)
        response.raise_for_status()

        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)

        with path.open("wb") as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)

        print(f"Downloaded: {output_path}")
    except requests.RequestException as error:
        print(f"Could not download {url}: {error}")
    except OSError as error:
        print(f"Could not save {output_path}: {error}")


def download_files(urls: list[str], output_paths: list[str]) -> None:
    """Download several files simultaneously using separate threads."""
    if len(urls) != len(output_paths):
        raise ValueError("The number of URLs and output paths must match.")

    threads = []

    for url, output_path in zip(urls, output_paths):
        thread = Thread(target=download_file, args=(url, output_path))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()


if __name__ == "__main__":
    urls = [
        "https://www.example.com/",
        "https://www.python.org/",
    ]
    output_paths = [
        "downloads/example.html",
        "downloads/python.html",
    ]

    download_files(urls, output_paths)
