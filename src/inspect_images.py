from pathlib import Path
import cv2

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_IMAGE_DIR = PROJECT_ROOT / "data" / "original"


def load_images(image_dir=DEFAULT_IMAGE_DIR):
    img_dir = Path(image_dir)
    images = {}

    if not img_dir.exists():
        print(f"Image folder not found: {img_dir}")
        return images

    for path in img_dir.glob("*.png"):
        image = cv2.imread(str(path))

        if image is None:
            print(f"Could not load {path.name}")
            continue

        images[path.name] = image
        print(path.name, image.shape, image.dtype, image.min(), image.max())

    if not images:
        print(f"No .png images found in {img_dir}")

    return images

    