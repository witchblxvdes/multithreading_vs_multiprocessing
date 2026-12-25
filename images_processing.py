from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image


def resize_image(
    image_path: str,
    output_path: str,
    image_size: tuple[int, int],
) -> None:
    """Resize one image and save the result."""
    try:
        with Image.open(image_path) as image:
            resized_image = image.resize(image_size)
            output = Path(output_path)
            output.parent.mkdir(parents=True, exist_ok=True)
            resized_image.save(output)
        print(f"Processed: {image_path}")
    except (OSError, ValueError) as error:
        print(f"Could not process {image_path}: {error}")


def resize_images(
    image_paths: list[str],
    output_paths: list[str],
    image_size: tuple[int, int] = (800, 600),
    max_workers: int = 3,
) -> None:
    """Resize multiple images concurrently using a thread pool."""
    if len(image_paths) != len(output_paths):
        raise ValueError("The number of input and output paths must match.")
    if max_workers <= 0:
        raise ValueError("max_workers must be positive.")

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [
            executor.submit(resize_image, image_path, output_path, image_size)
            for image_path, output_path in zip(image_paths, output_paths)
        ]

        for future in futures:
            future.result()


if __name__ == "__main__":
    image_paths = [
        "images/image1.jpg",
        "images/image2.jpg",
        "images/image3.jpg",
    ]
    output_paths = [
        "resized/photo1.jpg",
        "resized/photo2.jpg",
        "resized/photo3.jpg",
    ]

    resize_images(image_paths, output_paths)
