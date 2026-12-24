from sentence_transformers import SentenceTransformer
from PIL import Image
import torch

def get_image_embedding(image_path: str):
    """Generate an embedding for an image using a CLIP model."""
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = SentenceTransformer('clip-ViT-B-32', device=device)

    try:
        embedding = model.encode(Image.open(image_path))
        return embedding
    except Exception as e:
        print(f"Error generating embedding for {image_path}: {e}")
        return None
