from sqlalchemy import create_engine, and_
from sqlalchemy.orm import sessionmaker
from typing import List, Optional
from pathlib import Path
from datetime import datetime

from src.database.models import Base, Image, ImageGroup, Directory

DATABASE_URL = "sqlite:///data/photos.db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_tables():
    """Create the database tables."""
    Base.metadata.create_all(bind=engine)

def get_session():
    """Get a new database session."""
    return SessionLocal()

def configure_directories(session, source_dir: str, output_dir: str) -> Directory:
    """Configure or update the directory paths."""
    directory = session.query(Directory).first()
    
    if directory:
        directory.source_path = source_dir
        directory.mirror_path = output_dir
    else:
        directory = Directory(
            source_path=source_dir,
            mirror_path=output_dir,
            status='configured',
            last_processed=datetime.utcnow()
        )
        session.add(directory)
    
    session.commit()
    session.refresh(directory)
    return directory

def add_image(session, file_path: Path, relative_path: Path, directory_id: int) -> Image:
    """Add a new image to the database."""
    image = Image(
        file_path=str(file_path),
        file_name=file_path.name,
        relative_path=str(relative_path),
        directory_id=directory_id,
        status='unprocessed'
    )
    session.add(image)
    session.commit()
    session.refresh(image)
    return image

def get_image_by_path(session, file_path: str) -> Optional[Image]:
    """Get an image by its file path."""
    return session.query(Image).filter(Image.file_path == file_path).first()

def get_unprocessed_images(session) -> List[Image]:
    """Get all images that have not been processed yet."""
    return session.query(Image).filter(Image.status == 'unprocessed').all()

def update_image_group(session, image_id: int, group_id: int):
    """Update the group of an image."""
    # Validate that the group_id exists in the ImageGroup table
    group = session.query(ImageGroup).filter(ImageGroup.id == group_id).first()
    if not group:
        raise ValueError(f"Group with ID {group_id} does not exist in the database.")
    
    session.query(Image).filter(Image.id == image_id).update({"group_id": group_id})
    session.commit()

def get_processed_images_with_embeddings(session) -> List[Image]:
    """Get all images that have been processed and have an embedding."""
    return session.query(Image).filter(Image.status == 'processed_part2', Image.embedding != None).all()

def add_image_group(session, name: str) -> ImageGroup:
    """Add a new image group to the database."""
    group = ImageGroup(name=name)
    session.add(group)
    session.commit()
    session.refresh(group)
    return group

def get_all_images(session) -> List[Image]:
    """Get all images from the database."""
    return session.query(Image).all()

def get_images_by_group(session, group_id: int) -> List[Image]:
    """Get all images from a specific group."""
    return session.query(Image).filter(Image.group_id == group_id).all()

def update_image_status(session, image_id: int, status: str):
    """Update the status of an image."""
    session.query(Image).filter(Image.id == image_id).update({"status": status})
    session.commit()

def get_images_by_status(session, status: str) -> List[Image]:
    """Get all images with a specific status."""
    return session.query(Image).filter(Image.status == status).all()

def update_image_path(session, image_id: int, new_path: str):
    """Update the file path of an image."""
    try:
        session.query(Image).filter(Image.id == image_id).update({"file_path": new_path})
        session.commit()
    except Exception as e:
        raise RuntimeError(f"Failed to update image path: {str(e)}")
