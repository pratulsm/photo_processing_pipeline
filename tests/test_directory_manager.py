import pytest
from pathlib import Path
from src.utils.directory_manager import DirectoryManager, DirectoryConfig

@pytest.fixture
def test_dirs(tmp_path):
    source_dir = tmp_path / "source"
    output_dir = tmp_path / "output"
    source_dir.mkdir()
    return DirectoryConfig(source_path=source_dir, output_path=output_dir)

@pytest.fixture
def dir_manager(test_dirs):
    return DirectoryManager(test_dirs)

def create_test_files(source_dir):
    """Create test image files in the source directory."""
    (source_dir / "dir1").mkdir()
    (source_dir / "dir1" / "test1.jpg").touch()
    (source_dir / "dir1" / "test2.png").touch()
    (source_dir / "dir2").mkdir()
    (source_dir / "dir2" / "test3.jpeg").touch()
    return [
        source_dir / "dir1" / "test1.jpg",
        source_dir / "dir1" / "test2.png",
        source_dir / "dir2" / "test3.jpeg"
    ]

def test_create_mirror_structure(dir_manager, test_dirs):
    """Test creating mirror directory structure."""
    subdir = test_dirs.source_path / "subdir"
    subdir.mkdir()
    
    mirror_path = dir_manager.create_mirror_structure(subdir)
    assert mirror_path.exists()
    assert mirror_path.is_dir()
    assert mirror_path == test_dirs.output_path / "subdir"

def test_get_relative_path(dir_manager, test_dirs):
    """Test getting relative path."""
    file_path = test_dirs.source_path / "dir1" / "test.jpg"
    relative_path = dir_manager.get_relative_path(file_path)
    assert str(relative_path) == "dir1/test.jpg"

def test_scan_directory(dir_manager, test_dirs):
    """Test scanning directory for images."""
    test_files = create_test_files(test_dirs.source_path)
    
    found_files = dir_manager.scan_directory(test_dirs.source_path)
    assert len(found_files) == len(test_files)
    
    found_paths = [str(f[0]) for f in found_files]
    expected_paths = [str(f) for f in test_files]
    assert sorted(found_paths) == sorted(expected_paths)

def test_validate_paths(dir_manager, test_dirs):
    """Test path validation."""
    assert dir_manager.validate_paths() == True
    
    # Test with non-existent source
    bad_config = DirectoryConfig(
        source_path=Path("/nonexistent"),
        output_path=test_dirs.output_path
    )
    bad_manager = DirectoryManager(bad_config)
    assert bad_manager.validate_paths() == False

def test_move_file(dir_manager, test_dirs):
    """Test moving a file to mirror structure."""
    source_file = test_dirs.source_path / "test.jpg"
    source_file.touch()
    
    relative_path = Path("test.jpg")
    new_path = dir_manager.move_file(source_file, relative_path)
    
    assert new_path.exists()
    assert new_path.parent == test_dirs.output_path
    assert not source_file.exists()  # Original file should be moved
