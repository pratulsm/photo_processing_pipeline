# System Architecture

## High-Level Components

```mermaid
graph TD
    subgraph Input
        A[OneDrive Sync] --> B{Local Photo Directory};
    end

    subgraph Processing Pipeline
        B --> C[Image Processor];
        C --> D[1. Duplicate Check (ImageHash)];
        C --> E[2. Quality Score (pyiqa + OpenCV)];
        C --> F[3. Semantic Embedding (CLIP)];
    end

    subgraph Data & Grouping
        D --> G[SQLite Database];
        E --> G;
        F --> H[Similarity Clustering (HDBSCAN)];
        H --> G;
    end

    subgraph User Interface
        G --> I[Streamlit UI];
        I --> J{User Review & Decisions};
    end

    subgraph Output
        J --> K[File Management (Keep/Delete)];
    end
```

## Component Details

### 1. Photo Input
- **Source:** A local directory on the user's machine (e.g., `C:\Users\User\OneDrive\Pictures`).
- **Mechanism:** The user relies on the native Windows OneDrive client to sync photos from their cloud account to this local directory. The application will watch this directory for new files.

### 2. Processing Pipeline
The core processing pipeline will execute the following steps for each new image:

#### a. Near-Duplicate Detection
- **Tool:** `ImageHash` library.
- **Process:** A perceptual hash (pHash or dHash) is generated for each image. This hash is used to quickly identify and flag near-identical images, which can be treated as duplicates.

#### b. AI-Powered Quality Assessment
- **Primary Tool:** `pyiqa` library.
- **Process:** A pre-trained IQA (Image Quality Assessment) model from `pyiqa` will be used to generate a quality score for each image. This leverages the RTX 2070 GPU for fast inference.
- **Secondary Metric:** `OpenCV` will be used to calculate the variance of the Laplacian, providing a strong measure of image sharpness/focus. The final quality score can be a combination of the `pyiqa` score and this sharpness metric.

#### c. Semantic Similarity Grouping
- **Tool:** `sentence-transformers` (for CLIP) and `hdbscan`.
- **Process:**
    1.  **Embedding Generation:** A pre-trained CLIP model (`clip-ViT-B-32`) generates a vector embedding for each image, capturing its semantic content. This is a GPU-intensive task.
    2.  **Clustering:** The `HDBSCAN` algorithm clusters the embeddings. This automatically groups visually similar photos (e.g., from the same burst shot) without needing to pre-define the number of clusters.

### 3. Database
- **Technology:** SQLite3.
- **Schema:**
    ```sql
    CREATE TABLE images (
        id INTEGER PRIMARY KEY,
        file_path TEXT NOT NULL UNIQUE,
        file_name TEXT NOT NULL,
        perceptual_hash TEXT,
        quality_score REAL,
        sharpness_score REAL,
        embedding BLOB,
        group_id INTEGER,
        status TEXT DEFAULT 'unprocessed', -- unprocessed, processed, keep, delete
        capture_time DATETIME,
        metadata_exif JSON
    );

    CREATE TABLE image_groups (
        id INTEGER PRIMARY KEY,
        name TEXT,
        best_image_id INTEGER,
        FOREIGN KEY(best_image_id) REFERENCES images(id)
    );
    ```

### 4. Streamlit UI
The user interface will provide the following views and functions:
- **Gallery View:** Displays all processed images, with filtering and sorting options based on quality, date, etc.
- **Group View:** When a user selects a group, this view displays all images in that group side-by-side.
- **Pre-selection:** The image with the highest `quality_score` in each group is automatically highlighted as the recommended "best" shot.
- **User Actions:** Buttons for each image to `Keep` or `Delete`. The user can override the pre-selected "best" shot.
- **File Management:** A final "Apply Changes" button will execute the file operations (moving files to a `deleted` sub-folder or a `selects` folder).

### 5. Hardware Utilization
- **RTX 2070 GPU:** Will be used for accelerating the `pyiqa` quality assessment and `CLIP` embedding generation.
- **Ryzen 5700X CPU:** The multi-core capabilities will be used for parallelizing file I/O, data preprocessing with OpenCV, and other non-GPU tasks.
