# Project Memory Bank

This document is the single source of truth for the [Project Name] project. It contains all necessary information regarding specifications, goals, architecture, and tasks.

## 1. Project Specifications

*   **Project Name:** [Project Name]
*   **Project Description:** [A detailed description of what the project is, what problems it solves, and who its target users are.]
*   **Key Features:**
    *   [Feature 1]
    *   [Feature 2]
    *   [Feature 3]
*   **Technology Stack:**
    *   **Frontend:** [e.g., React, Vue, Svelte]
    *   **Backend:** [e.g., Node.js, Python (Django/Flask), Go]
    *   **Database:** [e.g., PostgreSQL, MongoDB, MySQL]
    *   **Infrastructure:** [e.g., Docker, Kubernetes, AWS/GCP/Azure]

## 2. Objectives & Goals

*   **Primary Objective:** [The main, overarching goal of the project.]
*   **Key Goals:**
    *   [Goal 1: e.g., Achieve a user satisfaction score of 90% within the first 6 months post-launch.]
    *   [Goal 2: e.g., Ensure API response times are below 200ms for 99% of requests.]
    *   [Goal 3: e.g., Maintain 95% test coverage across the backend services.]
*   **Success Metrics:**
    *   [Metric 1: e.g., User satisfaction surveys.]
    *   [Metric 2: e.g., APM (Application Performance Monitoring) data.]
    *   [Metric 3: e.g., Code coverage reports from CI/CD pipeline.]

## 3. Rules & Guidelines

*   **Branching Strategy:** We follow a GitFlow-like model.
    *   `main`: Production-ready code. All merges into `main` come from pull requests.
    *   `develop`: The primary development branch. Feature branches are created from `develop`.
    *   `feature/<task-id>-<short-description>`: Branches for new features.
    *   `bugfix/<task-id>-<short-description>`: Branches for bug fixes.
*   **Commit Messages:** Follow the Conventional Commits specification.
*   **Code Style:** [e.g., Prettier for formatting, ESLint for linting. Adhere to the `.prettierrc` and `.eslintrc` files in the repo.]
*   **Pull Requests (PRs):**
    *   One task per pull request.
    *   The PR description must link to the task in this Memory Bank.
    *   PRs must be reviewed and approved by at least one other team member before merging.
    *   All CI checks must pass.
*   **Memory Bank Updates:** The `MEMORY.md` file must be updated with any significant changes, task completions, or new tasks as part of the same PR.

## 4. Project Directory Structure

```
.
├── .github/              # GitHub Actions, issue templates, etc.
├── docs/                 # Project documentation
├── src/                  # Source code
│   ├── api/              # Backend API code
│   ├── app/              # Frontend application code
│   └── shared/           # Shared libraries/utilities
├── tests/                # Automated tests
├── .gitignore
├── copilot-instructions.md # Instructions for the AI coding assistant
├── MEMORY.md             # This file
├── package.json
└── README.md
```

## 5. Tasks

This section tracks all work items for the project.

### Task Template

All new tasks must follow this template.

```markdown
---
**Task ID:** `TASK-XXX`
**Title:**
**Status:** To Do | In Progress | In Review | Done | Blocked
**Priority:** High | Medium | Low
**Assignee:**
**Reporter:**
**Created Date:** YYYY-MM-DD
**Due Date:** YYYY-MM-DD
**Description:**
[Detailed explanation of the task. What is the problem? Why does it need to be solved? What is the expected outcome?]

**Acceptance Criteria / Definition of Done:**
- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

**Implementation Steps:**
1.  [Clear, actionable step 1]
2.  [Clear, actionable step 2]
3.  [Clear, actionable step 3]

**Block Diagram / Flowchart:**
[Optional: Use Mermaid syntax or link to an image to visualize the architecture or flow.]

**Timeline:**
*   Estimated Effort: [e.g., 2 days, 8 hours]

**Code Quality Goals:**
*   Test Coverage: [e.g., Achieve >90% unit test coverage for new/modified code.]
*   Linter: [e.g., No new ESLint errors or warnings.]
*   Performance: [e.g., The new endpoint must respond in <150ms.]

**Verification Methodology:**
*   [How to verify the task is complete. e.g., "Run unit tests in `tests/api/test_new_feature.py`". "Manually test the user creation flow by following these steps..."]

**Related Pull Request:** [Link to PR when created]
---
```

### Immediate Tasks

---
**Task ID:** `TASK-001`
**Title:** Set up Initial Project Structure and CI/CD Pipeline
**Status:** To Do
**Priority:** High
**Assignee:**
**Reporter:** Gemini Code Assist
**Created Date:** 2023-10-27
**Due Date:** 2023-10-30
**Description:**
This task involves creating the basic directory structure for the project, initializing it as a Git repository, and setting up a basic CI/CD pipeline using GitHub Actions. The pipeline should run on every push to `main` and `develop` branches, and on every pull request.

**Acceptance Criteria / Definition of Done:**
- [ ] Project directory structure is created as defined in `MEMORY.md`.
- [ ] Project is initialized as a Git repository with `main` and `develop` branches.
- [ ] A basic GitHub Actions workflow is created in `.github/workflows/ci.yml`.
- [ ] The CI pipeline runs a simple "Hello World" style script to confirm it works.
- [ ] The CI pipeline runs on pushes to `main`/`develop` and on PRs targeting `develop`.

**Implementation Steps:**
1.  Create the directory structure: `src/`, `tests/`, `.github/workflows/`.
2.  Initialize Git: `git init`.
3.  Create `main` and `develop` branches.
4.  Create a file `.github/workflows/ci.yml`.
5.  In `ci.yml`, define a workflow that triggers on `push` (to `main`, `develop`) and `pull_request` (to `develop`).
6.  The workflow should have one job that checks out the code and runs a simple command like `echo "CI pipeline is working!"`.

**Block Diagram / Flowchart:**
N/A

**Timeline:**
*   Estimated Effort: 4 hours

**Code Quality Goals:**
*   The YAML for the GitHub Action should be well-formed and pass validation.

**Verification Methodology:**
*   Push a commit to a feature branch and open a PR against `develop`.
*   Confirm the GitHub Action runs and succeeds in the "Actions" tab of the GitHub repository.
*   Merge the PR and confirm the action runs on the push to `develop`.

**Related Pull Request:** [Link to PR when created]
---

### Compressed Document Summaries

- **Task ID:** `TASK-001` (Initial Project Setup and CI/CD Pipeline)
  - **Summary:** Establishes foundational project structure and automated CI/CD pipeline. Key actions include creating directory structure, initializing Git, setting up `main` and `develop` branches, and implementing GitHub Actions workflow. Outcome: Project is ready for development with automated testing and deployment pipelines.

- **Task ID:** `TASK-002` (CLI Directory Structure and Basic Operations)
  - **Summary:** Implements core CLI functionality for directory operations and basic file handling. Key actions include command line argument parsing, OneDrive directory tree traversal, and mirror directory structure creation. Outcome: Provides a command-line interface for directory operations and file handling.

- **Task ID:** `TASK-003` (Streamlit UI Core Implementation)
  - **Summary:** Implements the Streamlit UI with directory tree view and basic navigation. Key actions include creating directory tree view component, input/output directory selection UI, and directory navigation and browsing. Outcome: Provides a user-friendly interface for photo management with directory tree navigation.

- **Task ID:** `TASK-004` (Image Processing Pipeline Implementation)
  - **Summary:** Implements the core image processing pipeline with quality assessment and similarity detection. Key actions include image quality assessment, image similarity detection, metadata extraction, and processing queue management. Outcome: Enables automated image processing and organization with quality assessment and similarity detection.

- **Task ID:** `TASK-005` (Database and State Management)
  - **Summary:** Implements database schema and operations for tracking processed images and maintaining state. Key actions include database schema implementation, CRUD operations for image metadata, and processing state tracking. Outcome: Provides a robust database for storing image metadata and processing state.

### Future Tasks /