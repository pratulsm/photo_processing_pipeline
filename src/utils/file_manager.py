import logging
from pathlib import Path
from typing import Optional
from src.database.operations import (
    get_session, 
    get_images_by_status, 
    update_image_path, 
    add_image, 
    get_image_by_path,
    configure_directories
)
from src.utils.directory_manager import DirectoryManager, DirectoryConfig

logger = logging.getLogger(__name__)

def init_directory_manager(source_dir: str, output_dir: str) -> DirectoryManager:
    """Initialize the DirectoryManager with source and output directories."""
    config = DirectoryConfig(
        source_path=Path(source_dir),
        output_path=Path(output_dir)
    )
    return DirectoryManager(config)

def scan_directory(source_dir: str):
    """Scan a directory for new images and add them to the database."""
    session = get_session()
    
    try:
        # Get or create directory configuration
        source_path = Path(source_dir)
        output_path = source_path.parent / "processed_images"
        directory = configure_directories(session, str(source_path), str(output_path))
        
        # Initialize directory manager
        dir_manager = init_directory_manager(str(source_path), str(output_path))
        
        if not dir_manager.validate_paths():
            logger.error("Invalid directory configuration")
            return
        
        # Scan for images
        for file_path, relative_path in dir_manager.scan_directory(source_path):
            try:
                if not get_image_by_path(session, str(file_path)):
                    add_image(session, file_path, relative_path, directory.id)
                    logger.info(f"Added {file_path.name} to the database.")
            except Exception as e:
                logger.error(f"Error processing {file_path}: {e}")
                continue

    except Exception as e:
        logger.error(f"Error during directory scan: {e}")
    finally:
        session.close()

def finalize_decisions(output_dir: str):
    """Move files to their final locations based on their status."""
    session = get_session()
    
    try:
        output_path = Path(output_dir)
        selects_dir = output_path / "selects"
        rejects_dir = output_path / "rejects"

        selects_dir.mkdir(parents=True, exist_ok=True)
        rejects_dir.mkdir(parents=True, exist_ok=True)

        for status, target_dir in [('keep', selects_dir), ('delete', rejects_dir)]:
            images = get_images_by_status(session, status)
            
            for image in images:
                try:
                    source_path = Path(image.file_path)
                    relative_path = Path(image.relative_path)
                    new_path = target_dir / relative_path
                    
                    # Create parent directories if they don't exist
                    new_path.parent.mkdir(parents=True, exist_ok=True)
                    
                    # Move the file
                    if source_path.exists():
                        source_path.rename(new_path)
                        update_image_path(session, image.id, str(new_path))
                        logger.info(f"Moved {image.file_name} to {target_dir.name}.")
                    else:
                        logger.warning(f"Source file not found: {source_path}")
                
                except Exception as e:
                    logger.error(f"Error moving {image.file_name}: {e}")
                    continue

    except Exception as e:
        logger.error(f"Error during finalization: {e}")
    finally:
        session.close()
