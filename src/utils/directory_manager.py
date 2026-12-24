from pathlib import Path
import os
import logging
from typing import List, Tuple
from datetime import datetime
from dataclasses import dataclass

@dataclass
class DirectoryConfig:
    source_path: Path
    output_path: Path

class DirectoryManager:
    def __init__(self, config: DirectoryConfig):
        self.config = config
        self.logger = logging.getLogger(__name__)

    def create_mirror_structure(self, source_dir: Path) -> Path:
        """Creates a mirror directory structure in the output path."""
        try:
            relative_path = source_dir.relative_to(self.config.source_path)
            mirror_path = self.config.output_path / relative_path
            mirror_path.mkdir(parents=True, exist_ok=True)
            return mirror_path
        except Exception as e:
            self.logger.error(f"Error creating mirror structure for {source_dir}: {str(e)}")
            raise

    def get_relative_path(self, file_path: Path) -> Path:
        """Get the path relative to the source directory."""
        return file_path.relative_to(self.config.source_path)

    def get_mirror_path(self, relative_path: Path) -> Path:
        """Get the corresponding path in the mirror directory."""
        return self.config.output_path / relative_path

    def scan_directory(self, directory: Path) -> List[Tuple[Path, Path]]:
        """
        Scan a directory for images and return a list of (source_path, relative_path) tuples.
        """
        image_files = []
        allowed_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'}

        try:
            for file_path in directory.rglob('*'):
                if file_path.suffix.lower() in allowed_extensions:
                    relative_path = self.get_relative_path(file_path)
                    image_files.append((file_path, relative_path))
        except Exception as e:
            self.logger.error(f"Error scanning directory {directory}: {str(e)}")
            raise

        return image_files

    def validate_paths(self) -> bool:
        """Validate source and output paths."""
        try:
            if not self.config.source_path.exists():
                self.logger.error(f"Source path does not exist: {self.config.source_path}")
                return False

            if not self.config.source_path.is_dir():
                self.logger.error(f"Source path is not a directory: {self.config.source_path}")
                return False

            # Create output directory if it doesn't exist
            self.config.output_path.mkdir(parents=True, exist_ok=True)
            return True
        except Exception as e:
            self.logger.error(f"Error validating paths: {str(e)}")
            return False

    def move_file(self, source_file: Path, relative_path: Path) -> Path:
        """Move a file to its mirror location."""
        try:
            target_path = self.get_mirror_path(relative_path)
            target_path.parent.mkdir(parents=True, exist_ok=True)
            
            if not target_path.exists():
                os.rename(str(source_file), str(target_path))
            else:
                # If file exists, append timestamp to filename
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                new_name = f"{target_path.stem}_{timestamp}{target_path.suffix}"
                target_path = target_path.with_name(new_name)
                os.rename(str(source_file), str(target_path))
            
            return target_path
        except Exception as e:
            self.logger.error(f"Error moving file {source_file}: {str(e)}")
            raise
