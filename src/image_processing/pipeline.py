from src.database.operations import get_session, get_unprocessed_images, get_images_by_status
from src.image_processing.duplicates import get_perceptual_hash
from src.ai.quality_assessment import get_quality_score
from src.ai.similarity import get_image_embedding
from src.database.models import Image

def process_images_part1():
    """
    Process unprocessed images to calculate perceptual hash and quality score.
    """
    session = get_session()
    images_to_process = get_unprocessed_images(session)

    for image in images_to_process:
        print(f"Processing {image.file_path}...")
        try:
            # Calculate perceptual hash
            perceptual_hash = get_perceptual_hash(image.file_path)

            # Calculate quality score
            quality_score = get_quality_score(image.file_path)

            # Update database
            image.perceptual_hash = perceptual_hash
            image.quality_score = quality_score
            image.status = "processed_part1" # Mark as partially processed
            
            session.commit()
            print(f"Successfully processed part 1 for {image.file_path}")

        except Exception as e:
            print(f"Failed to process {image.file_path}: {e}")
            session.rollback()

    session.close()

def process_images_part2():
    """
    Generate embeddings for images that have been processed in part 1.
    """
    session = get_session()
    images_to_process = get_images_by_status(session, "processed_part1")

    for image in images_to_process:
        print(f"Generating embedding for {image.file_path}...")
        try:
            # Generate image embedding
            embedding = get_image_embedding(image.file_path)

            # Update database
            image.embedding = embedding
            image.status = "processed_part2"
            
            session.commit()
            print(f"Successfully generated embedding for {image.file_path}")

        except Exception as e:
            print(f"Failed to generate embedding for {image.file_path}: {e}")
            session.rollback()

    session.close()


if __name__ == '__main__':
    process_images_part1()
    process_images_part2()
