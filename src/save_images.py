from pathlib import Path
import cv2

PROJECT_ROOT = Path(__file__).resolve().parent.parent

def save_image(image, filename, output_dir="data/processed"): 
    output_path = PROJECT_ROOT / output_dir

    output_path.mkdir(parents=True, exist_ok=True)
    file_path = output_path / filename

    success = cv2.imwrite(str(file_path), image)

    if not success:
        print("Failed to save:", file_path)
        return

    print("Saved:", file_path)
