# Sprint 1: Core Pipeline and UI Foundation

This plan outlines the initial set of tasks to build the core functionality of the Photo Processing Pipeline.

---

### **Issue #1: Project Setup & Environment Configuration**

**Description:** Configure the development environment, install dependencies, and set up the basic project structure.

**Sub-tasks:**
- [x] Create a `requirements.txt` file with the following libraries:
    - `streamlit`
    - `torch`
    - `torchvision`
    - `pyiqa`
    - `sentence-transformers`
    - `hdbscan`
    - `imagehash`
    - `opencv-python`
    - `pandas`
    - `numpy`
    - `scikit-image`
- [ ] Initialize a virtual environment and install the dependencies.
- [x] Create the directory structure as defined in `memory-bank/architecture/system-design.md`.
- [x] Create a main entrypoint script `app.py`.

---

### **Issue #2: Database Setup**

**Description:** Implement the database schema and create helper functions for database interactions.

**Dependencies:** #1

**Sub-tasks:**
- [x] Create a module `src/database/models.py` to define the SQLAlchemy models for the `images` and `image_groups` tables as per the schema in `system-design.md`.
- [x] Create a module `src/database/operations.py` with functions to:
    - `create_connection()`
    - `create_tables()`
    - `add_image()`
    - `get_image_by_path()`
    - `update_image_group()`
    - `get_unprocessed_images()`

---

### **Issue #3: Image Processing - Hashing and Quality Scoring**

**Description:** Implement the first part of the image processing pipeline: perceptual hashing and quality/sharpness scoring.

**Dependencies:** #2

**Sub-tasks:**
- [x] Create a module `src/image_processing/duplicates.py` with a function `get_perceptual_hash(image_path)` that uses `ImageHash`.
- [x] Create a module `src/ai/quality_assessment.py`.
- [x] In `quality_assessment.py`, create a function `get_quality_score(image_path)` that:
    - Loads an image.
    - Uses a pre-trained `pyiqa` model to get a quality score (run on GPU).
    - Uses `OpenCV` to calculate the Laplacian variance for sharpness.
    - Returns a combined quality score.
- [x] Create a main processing script `src/image_processing/pipeline.py` that:
    - Gets unprocessed images from the database.
    - For each image, calculates the hash and quality scores.
    - Updates the database with the new data.

---

### **Issue #4: Image Processing - Similarity Grouping**

**Description:** Implement the second part of the image processing pipeline: generating embeddings and clustering images into groups.

**Dependencies:** #3

**Sub-tasks:**
- [x] In `src/ai/similarity.py`, create a function `get_image_embedding(image_path)` that uses a `sentence-transformers` CLIP model to generate an embedding for an image (run on GPU).
- [x] In `src/image_processing/pipeline.py`, add a step to generate embeddings for all images.
- [x] Create a new script `src/image_processing/clustering.py` that:
    - Fetches all embeddings from the database.
    - Uses `HDBSCAN` to cluster the embeddings.
    - Updates the `group_id` for each image in the database.

---

### **Issue #5: Streamlit UI - Basic Gallery View**

**Description:** Create the main gallery view in the Streamlit application to display all processed images.

**Dependencies:** #4

**Sub-tasks:**
- [x] In `app.py`, create a main Streamlit view.
- [x] Add a button to trigger the full processing pipeline (Issues #3 and #4).
- [x] Create a gallery view using `st.image` to display thumbnails of all images from the database.
- [x] Add filtering options (sidebar) to filter by quality score, capture date, or group ID.

---

### **Issue #6: Streamlit UI - Group Comparison View**

**Description:** Create the view for comparing images within a single group.

**Dependencies:** #5

**Sub-tasks:**
- [x] In the gallery view, make each image clickable.
- [x] When an image is clicked, navigate to a "Group View" that displays all images from the same group.
- [x] Use `st.columns` to display the images in the group side-by-side.
- [x] Highlight the image with the highest quality score as the "best" selection.
- [x] Add "Keep" and "Delete" buttons under each image. Clicking them should update the image `status` in the database.
- [x] Add a "Return to Gallery" button.

---

### **Issue #7: File Management**

**Description:** Implement the final step of the workflow: performing file operations based on user decisions.

**Dependencies:** #6

**Sub-tasks:**
- [x] Create two sub-directories in the main photo directory: `selects` and `rejects`.
- [x] In the Streamlit UI, add a "Finalize Decisions" button.
- [x] When clicked, a script `src/utils/file_manager.py` should:
    - Move all images marked as "keep" to the `selects` folder.
    - Move all images marked as "delete" to the `rejects` folder.
    - Update the database to reflect the new file locations.