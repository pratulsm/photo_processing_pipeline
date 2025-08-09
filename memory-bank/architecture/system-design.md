# System Architecture

## High-Level Components

```mermaid
graph TD
    A[Photo Input] --> B[Image Processor]
    B --> C[Quality Assessment AI]
    B --> D[Similarity Analysis]
    C --> E[SQLite Database]
    D --> E
    E --> F[Streamlit UI]
    F --> G[User Interaction]
    G --> H[File Organization]
    G --> I[GIF Creation]
    G --> J[Batch Renaming]
```

## Directory Structure

```
.
├── src/
│   ├── ai/                 # AI models for quality assessment
│   ├── image_processing/   # Image processing utilities
│   ├── database/          # Database models and operations
│   ├── ui/               # Streamlit UI components
│   └── utils/            # Helper utilities
├── tests/               # Test suite
├── docs/               # Documentation
├── memory-bank/        # Project memory and documentation
│   ├── project-specs/  # Project specifications
│   ├── architecture/   # System architecture
│   └── tasks/         # Task tracking
└── data/              # Sample data and database
```

## Component Details

### Image Processor
- Handles image loading and preprocessing
- Extracts metadata (EXIF data)
- Manages file organization by date/time

### Quality Assessment AI
- Deep learning model for image quality scoring
- Considers factors like focus, exposure, composition
- Provides quality metrics per image

### Similarity Analysis
- Computes image similarity scores
- Groups similar images
- Identifies burst shots and series

### Database Schema
```sql
CREATE TABLE images (
    id INTEGER PRIMARY KEY,
    path TEXT NOT NULL,
    quality_score FLOAT,
    capture_time DATETIME,
    group_id INTEGER,
    metadata JSON
);

CREATE TABLE image_groups (
    id INTEGER PRIMARY KEY,
    name TEXT,
    event_name TEXT,
    created_at DATETIME
);
```

### Streamlit UI Features
- Image gallery view
- Group comparison view
- Quality score visualization
- Batch operations interface
- Directory organization preview
