# Active Tasks

## Current Sprint

---
**Task ID:** `TASK-001`
**Title:** Initial Project Setup and Core Structure
**Status:** To Do
**Priority:** High
**Created Date:** 2025-08-09
**Due Date:** 2025-08-16

**Description:**
Set up the initial project structure including core modules, testing framework, and basic UI skeleton with support for OneDrive integration and mirror directory structure.

**Acceptance Criteria:**
- [ ] Project directory structure created
- [ ] Basic Streamlit UI with tree-view navigation for OneDrive folders
- [ ] Configurable input (OneDrive) and output directory paths
- [ ] Mirror directory structure implementation
- [ ] SQLite database initialized with directory tracking
- [ ] Testing framework set up
- [ ] CI pipeline configured

**Implementation Steps:**
1. Create project structure
2. Set up virtual environment
3. Initialize SQLite database
4. Create basic Streamlit UI
5. Set up pytest framework
6. Configure GitHub Actions

**Technical Requirements:**
* Python 3.9+
* Streamlit latest version
* SQLite3
* pytest for testing

**Testing Requirements:**
* Unit tests for database operations
* Basic UI tests
* CI pipeline verification

**Related Pull Request:** TBD
---

## Upcoming Tasks

### CLI Implementation Track

---
**Task ID:** `TASK-002`
**Title:** CLI Directory Structure and Basic Operations
**Priority:** High
**Created Date:** 2025-08-16
**Due Date:** 2025-08-23

**Description:**
Implement the core CLI functionality for directory operations and basic file handling.

**Acceptance Criteria:**
- [ ] Command line argument parsing for input/output directories
- [ ] OneDrive directory tree traversal
- [ ] Mirror directory structure creation
- [ ] Basic logging and error handling
- [ ] Unit tests for directory operations

**Technical Requirements:**
- pathlib for path operations
- click for CLI interface
- O365 for OneDrive integration
- pytest for testing

**Pull Request:** TBD

---
**Task ID:** `TASK-003`
**Title:** Streamlit UI Core Implementation
**Priority:** High
**Created Date:** 2025-08-16
**Due Date:** 2025-08-23

**Description:**
Implement the Streamlit UI with directory tree view and basic navigation.

**Acceptance Criteria:**
- [ ] Directory tree view component
- [ ] Input/Output directory selection UI
- [ ] Directory navigation and browsing
- [ ] Progress indicators
- [ ] Basic error handling and user feedback
- [ ] Integration tests for UI flows

**Technical Requirements:**
- streamlit-tree-select
- streamlit_option_menu
- O365 for OneDrive integration
- pytest-streamlit for testing

**Pull Request:** TBD

---
**Task ID:** `TASK-004`
**Title:** Image Processing Pipeline Implementation
**Priority:** Medium
**Created Date:** 2025-08-16
**Due Date:** 2025-08-30

**Description:**
Implement the core image processing pipeline with quality assessment and similarity detection.

**Acceptance Criteria:**
- [ ] Image quality assessment implementation
- [ ] Image similarity detection
- [ ] Metadata extraction
- [ ] Processing queue management
- [ ] Unit tests for image processing
- [ ] Performance optimization for RTX 2070

**Technical Requirements:**
- PIL/Pillow
- opencv-python
- dlib
- tensorflow-hub
- imagehash
- CUDA toolkit for GPU acceleration

**Pull Request:** TBD

---
**Task ID:** `TASK-005`
**Title:** Database and State Management
**Priority:** Medium
**Created Date:** 2025-08-16
**Due Date:** 2025-08-30

**Description:**
Implement database schema and operations for tracking processed images and maintaining state.

**Acceptance Criteria:**
- [ ] Database schema implementation
- [ ] CRUD operations for image metadata
- [ ] Processing state tracking
- [ ] Directory mapping storage
- [ ] Migration scripts
- [ ] Unit tests for database operations

**Technical Requirements:**
- SQLite3
- SQLAlchemy
- alembic for migrations
- pytest-sqlalchemy for testing

**Pull Request:** TBD
