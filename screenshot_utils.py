import hashlib
from datetime import datetime
from pathlib import Path
from mss import mss
from PIL import Image

SNAPS_DIR = Path(__file__).parent / "snaps"
SNAPS_DIR.mkdir(parents=True, exist_ok=True)

def take_screenshot() -> Path:
    """Takes a full-screen screenshot and returns the path to the saved image."""
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filepath = SNAPS_DIR / f"snap_{timestamp}.png"
    with mss() as sct:
        sct.shot(output=str(filepath))
    print(f"Saved {filepath}")
    return filepath

def get_image_hash(image_path: Path) -> str:
    """Calculates the SHA256 hash of an image file."""
    hasher = hashlib.sha256()
    with open(image_path, "rb") as f:
        while chunk := f.read(8192):
            hasher.update(chunk)
    return hasher.hexdigest()

def stitch_images(image_paths: list[Path], output_path: Path) -> Path:
    """Stitches multiple images vertically into a single image and saves it."""
    if not image_paths:
        raise ValueError("No image paths provided for stitching.")

    images = [Image.open(path) for path in image_paths]

    # Assume all images have the same width and stack them vertically
    widths, heights = zip(*(i.size for i in images))
    max_width = max(widths)
    total_height = sum(heights)

    new_image = Image.new('RGB', (max_width, total_height))

    y_offset = 0
    for img in images:
        new_image.paste(img, (0, y_offset))
        y_offset += img.size[1]

    new_image.save(output_path)
    print(f"Stitched images saved to {output_path}")
    return output_path
