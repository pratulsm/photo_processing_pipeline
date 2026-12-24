import torch
import pyiqa
import cv2
from PIL import Image
from torchvision import transforms

def get_quality_score(image_path: str) -> float:
    """Calculate the quality score of an image."""
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    # Create a IQA model
    iqa_model = pyiqa.create_model('hyperiqa', device=device)

    quality_score = 0.0
    sharpness_score = 0.0

    try:
        # Load image and convert to tensor
        img_pil = Image.open(image_path).convert("RGB")
        transform = transforms.ToTensor()
        img_tensor = transform(img_pil).unsqueeze(0).to(device) # Add batch dimension and move to device

        # Quality Score
        quality_score = iqa_model(img_tensor).item()

        # Sharpness Score
        img_cv = cv2.imread(image_path)
        gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
        sharpness_score = cv2.Laplacian(gray, cv2.CV_64F).var()

    except Exception as e:
        print(f"Error processing {image_path} for quality and sharpness: {e}")

    # TODO: Improve the combination of quality and sharpness scores.
    # For now, we are just adding them. A weighted average might be better.
    combined_score = quality_score + sharpness_score
    
    return combined_score
