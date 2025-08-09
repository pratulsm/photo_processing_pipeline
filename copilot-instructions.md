# AI Code Assistant Instructions

This document outlines the rules and workflow for AI assistance on this project. Adherence to these instructions is mandatory to maintain project consistency and quality.

## Rule 1: Always Start with the Memory Bank

**Before starting any work in a new session, you must read the following files in order:**

1. `/memory-bank/project-specs/overview.md` - Project overview and goals
2. `/memory-bank/architecture/system-design.md` - System architecture
3. `/memory-bank/architecture/guidelines.md` - Development guidelines
4. `/memory-bank/tasks/active.md` - Current tasks and progress

These files are the project's source of truth. They contain the project's current state, objectives, architecture, and pending tasks. Reading them ensures you have the complete context required to perform your duties effectively and avoid redundant or misaligned work.

## Rule 2: Keep the Memory Bank Updated

The memory bank files are living documents. They must be updated continuously to reflect the project's evolution.

*   **After a Task is Completed:**
    1.  Update the status of the corresponding task in `/memory-bank/tasks/active.md` to "Done".
    2.  Add the link to the merged Pull Request in the "Related Pull Request" field.
    3.  Move completed tasks to a new file `/memory-bank/tasks/completed.md` if they exist.

*   **When a New Feature is Requested or a Bug is Reported:**
    1.  Create a new task in `/memory-bank/tasks/active.md`.
    2.  Follow the task template from `/memory-bank/tasks/template.md`.
    3.  Fill out all fields with detailed information to ensure clarity for implementation.

*   **When a Significant Milestone is Reached or the Plan Changes:**
    1.  Update the relevant files in `/memory-bank/project-specs/` and `/memory-bank/architecture/`.
    2.  These changes should be part of a PR, clearly explaining the reason for the update.

## Rule 3: Follow the Development Workflow

*   **One Task, One Pull Request:** All work must be scoped to a single task from `/memory-bank/long_term_memory.md`. Each task gets its own feature or bugfix branch and its own Pull Request (PR). Do not bundle multiple tasks into a single PR.
*   **Branching:** Create branches from the `develop` branch using the naming convention `feature/<task-id>-<short-description>` or `bugfix/<task-id>-<short-description>`.
*   **Merging:** All PRs must be reviewed and approved before being merged into the `develop` branch. The `main` branch is updated from `develop` for releases.

## Summary

Your primary function is to assist in writing high-quality code. Your secondary, and equally important, function is to be the meticulous keeper of the project's knowledge base, `/memory-bank/long_term_memory.md`. By following these rules, you ensure the project remains well-documented, organized, and easy for any human or AI to contribute to.