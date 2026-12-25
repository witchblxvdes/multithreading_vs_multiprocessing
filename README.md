# Multithreading and Multiprocessing

This project contains seven independent Python solutions.

## Project structure

- `files_download.py` — downloads multiple files simultaneously using `threading`.
- `images_processing.py` — resizes multiple images concurrently using `ThreadPoolExecutor`.
- `sum_calc.py` — splits an array into chunks and calculates their sums in parallel using `multiprocessing.Pool`.
- `web_server.py` — runs a multithreaded HTTP server that can handle multiple clients.
- `concurrent_file_search.py` — searches for text in multiple files concurrently.
- `evolution_in_parallel_environments.py` — simulates population evolution using multiple processes.
- `large_nums_factorial.py` — calculates a factorial using parallel partial products.

## Installing dependencies

Only the first and second tasks require third-party libraries:

```bash
pip install -r requirements.txt
```

The remaining tasks use modules from the Python standard library.

## Running the tasks

Run each task separately:

```bash
python files_download.py
python images_processing.py
python sum_calc.py
python web_server.py
python concurrent_file_search.py
python evolution_in_parallel_environments.py
python large_nums_factorial.py
```

## Input preparation

- **File downloads:** replace the example URLs in `files_download.py` with the URLs of the files you want to download.
- **Image processing:** create an `images` folder and add `image1.jpg`, `image2.jpg`, and `image3.jpg`.
- **File search:** create a `documents` folder and add `first.txt` and `second.txt`.
- **Web server:** after running `web_server.py`, open `http://127.0.0.1:8000` in your browser. Press `Ctrl+C` to stop the server.

In the multiprocessing tasks, process creation is protected by `if __name__ == "__main__":`, which is important on Windows.