import pytest
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.database.models import Base, Directory, Image
from src.database.operations import (
    configure_directories,
    add_image,
    get_session,
    get_images_by_status,
    update_image_path
)

@pytest.fixture
def test_db():
    """Create a test database."""
    engine = create_engine('sqlite:///:memory:')
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    return Session()

def test_configure_directories(test_db):
    """Test configuring source and output directories."""
    source_dir = "/test/source"
    output_dir = "/test/output"
    
    # Test creating new configuration
    directory = configure_directories(test_db, source_dir, output_dir)
    assert directory.source_path == source_dir
    assert directory.mirror_path == output_dir
    assert directory.status == 'configured'
    
    # Test updating existing configuration
    new_source = "/test/new_source"
    new_output = "/test/new_output"
    updated_directory = configure_directories(test_db, new_source, new_output)
    assert updated_directory.source_path == new_source
    assert updated_directory.mirror_path == new_output
    assert updated_directory.id == directory.id  # Should be the same record

def test_add_image(test_db):
    """Test adding a new image to the database."""
    # Set up test directory
    directory = Directory(source_path="/test", mirror_path="/test_out", status="configured")
    test_db.add(directory)
    test_db.commit()
    
    # Test adding image
    file_path = Path("/test/image.jpg")
    relative_path = Path("image.jpg")
    image = add_image(test_db, file_path, relative_path, directory.id)
    
    assert image.file_path == str(file_path)
    assert image.file_name == "image.jpg"
    assert image.relative_path == str(relative_path)
    assert image.directory_id == directory.id
    assert image.status == "unprocessed"

def test_get_images_by_status(test_db):
    """Test retrieving images by status."""
    # Add test images with different statuses
    img1 = Image(file_path="/test/1.jpg", file_name="1.jpg", status="keep")
    img2 = Image(file_path="/test/2.jpg", file_name="2.jpg", status="delete")
    img3 = Image(file_path="/test/3.jpg", file_name="3.jpg", status="keep")
    
    test_db.add_all([img1, img2, img3])
    test_db.commit()
    
    keep_images = get_images_by_status(test_db, "keep")
    delete_images = get_images_by_status(test_db, "delete")
    
    assert len(keep_images) == 2
    assert len(delete_images) == 1
    assert all(img.status == "keep" for img in keep_images)
    assert all(img.status == "delete" for img in delete_images)

def test_update_image_path(test_db):
    """Test updating image file path."""
    # Add test image
    image = Image(file_path="/test/old.jpg", file_name="old.jpg")
    test_db.add(image)
    test_db.commit()
    
    # Update path
    new_path = "/test/new.jpg"
    update_image_path(test_db, image.id, new_path)
    
    updated_image = test_db.query(Image).get(image.id)
    assert updated_image.file_path == new_path
