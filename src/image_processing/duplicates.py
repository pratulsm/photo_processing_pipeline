from PIL import Image
import imagehash

def get_perceptual_hash(image_path: str) -> str:
    """Calculate the perceptual hash of an image."""
    try:
        with Image.open(image_path) as img:
            return str(imagehash.phash(img))
    except Exception as e:
        print(f"Error processing {image_path}: {e}")
        return ""
