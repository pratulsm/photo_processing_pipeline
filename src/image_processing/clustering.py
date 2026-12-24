import hdbscan
import numpy as np
from src.database.operations import get_session, get_processed_images_with_embeddings, update_image_group, add_image_group, update_image_status

def cluster_images():
    """Cluster images based on their embeddings and assign group IDs."""
    session = get_session()
    images = get_processed_images_with_embeddings(session)

    if not images:
        print("No images with embeddings to cluster.")
        return

    embeddings = np.array([image.embedding for image in images])

    clusterer = hdbscan.HDBSCAN(min_cluster_size=2, min_samples=1)
    clusterer.fit(embeddings)

    labels = clusterer.labels_

    # Create new image groups in the database
    num_groups = labels.max() + 1
    for i in range(num_groups):
        group_name = f"Group {i+1}"
        add_image_group(session, group_name)

    # Update the group_id for each image
    for image, label in zip(images, labels):
        if label != -1: # -1 means noise point (not in any cluster)
            update_image_group(session, image.id, label + 1) # group_id is 1-based
        
        update_image_status(session, image.id, "processed")

    session.close()

if __name__ == '__main__':
    cluster_images()
