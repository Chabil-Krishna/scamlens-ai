import os
import shutil
import pytesseract

from io import BytesIO
from pathlib import Path
from PIL import Image, ImageOps, UnidentifiedImageError

MAX_FILE_SIZE = 5 * 1024 * 1024
MAX_PIXELS = 20_000_000

tesseract_path = (
    os.getenv("TESSERACT_CMD")
    or shutil.which("tesseract")
)

if not tesseract_path:
    windows_path = Path(
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )

    if windows_path.exists():
        tesseract_path = str(windows_path)

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path


def extract_text(image_bytes):

    if not image_bytes:
        raise ValueError("Image cannot be empty.")

    if len(image_bytes) > MAX_FILE_SIZE:
        raise ValueError("Image must be smaller than 5 MB.")

    try:
        with Image.open(BytesIO(image_bytes)) as source:

            if source.format not in {"PNG", "JPEG", "WEBP"}:
                raise ValueError("Only PNG, JPEG and WEBP are supported.")

            if source.width * source.height > MAX_PIXELS:
                raise ValueError("Image resolution is too large.")

            image = ImageOps.exif_transpose(source)
            image = ImageOps.grayscale(image)
            image = ImageOps.autocontrast(image)

            text = pytesseract.image_to_string(
                image,
                lang="eng",
                config="--psm 6",
                timeout=15
            ).strip()

    except (UnidentifiedImageError, Image.DecompressionBombError, OSError) as error:
        raise ValueError("Invalid or unreadable image.") from error

    if not text:
        raise ValueError("No readable text detected in the image.")

    return text


if __name__ == "__main__":

    image_path = input("Enter screenshot path: ").strip().strip('"')

    try:
        image_bytes = Path(image_path).read_bytes()
        text = extract_text(image_bytes)

        print("\nExtracted Text:\n")
        print(text)

    except Exception as error:
        print("Error:", error)