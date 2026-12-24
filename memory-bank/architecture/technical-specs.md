# Technical Specifications

## Hardware Optimization Details

### GPU Acceleration (RTX 2070 8GB)
- CUDA-accelerated image processing via OpenCV-GPU
- Batch processing optimization: 8GB VRAM allows for ~400-500 images in parallel
- TensorFlow GPU acceleration for quality assessment models
- GPU memory management for concurrent processing

### CPU Utilization (Ryzen 5700x)
- Multi-threaded image processing using all 8 cores
- Process pool for parallel image analysis
- Async I/O for file operations
- Thread pool for UI responsiveness

### Memory Management (64GB DDR4)
- Large image batch caching
- Memory-mapped file operations for large datasets
- Preloaded ML models in memory
- Efficient garbage collection strategy

## Implementation Details

### Directory Operations
```python
from pathlib import Path
from O365 import Account
import shutil

class DirectoryManager:
    def __init__(self, onedrive_path: Path, output_path: Path):
        self.onedrive_path = onedrive_path
        self.output_path = output_path
        
    def create_mirror_structure(self, source_dir: Path) -> Path:
        """Creates a mirror directory structure in the output path"""
        relative_path = source_dir.relative_to(self.onedrive_path)
        mirror_path = self.output_path / relative_path
        mirror_path.mkdir(parents=True, exist_ok=True)
        return mirror_path
```

### Image Processing Pipeline
```python
import cv2
import numpy as np
from concurrent.futures import ThreadPoolExecutor

class ImageProcessor:
    def __init__(self, gpu_device: int = 0):
        self.gpu_device = gpu_device
        cv2.cuda.setDevice(self.gpu_device)
        
    def process_batch(self, images: List[Path], batch_size: int = 64):
        """Process images in GPU-optimized batches"""
        with ThreadPoolExecutor(max_workers=8) as executor:
            for batch in self._create_batches(images, batch_size):
                futures = [executor.submit(self._process_single, img) 
                          for img in batch]
```

### Database Schema
```sql
CREATE TABLE directories (
    id INTEGER PRIMARY KEY,
    source_path TEXT NOT NULL,
    mirror_path TEXT NOT NULL,
    status TEXT DEFAULT 'pending',
    last_processed TIMESTAMP
);

CREATE TABLE processed_images (
    id INTEGER PRIMARY KEY,
    directory_id INTEGER,
    original_path TEXT NOT NULL,
    new_path TEXT NOT NULL,
    quality_score FLOAT,
    processing_date TIMESTAMP,
    FOREIGN KEY (directory_id) REFERENCES directories(id)
);
```

### Streamlit UI Components
```python
import streamlit as st
from streamlit_tree_select import tree_select

def render_directory_tree():
    """Render OneDrive directory tree with selection"""
    st.sidebar.title("Source Directory")
    
    tree_data = create_directory_tree()
    selected = tree_select(tree_data)
    
    if selected:
        st.session_state.current_directory = selected
        show_directory_contents(selected)
```
