# Feature Specification: Todo In-Memory Python Console App - Basic Functionality

**Feature Branch**: `001-todo-basic-functionality`
**Created**: 2026-01-02
**Status**: Draft
**Input**: User description: "Phase I: Todo In-Memory Python Console App - Basic Functionality. Target audience: Spec-Kit Plus evaluation process and future phases (reviewers judging adherence to agentic workflow). Constraints: Python 3.13+ only, CLI only (no GUI/web), in-memory storage only (no files/databases), no manual coding (all via Claude Code), proper Python package structure under /src, include README.md and CLAUDE.md. Not building: persistent storage, due dates/priorities/categories/tags/subtasks, sorting/filtering/searching, undo/redo, multi-user/auth, advanced CLI libraries, unit tests, error logging to files."

## Clarifications

### Session 2026-01-02

- Q: How should the system handle empty or whitespace-only titles when adding a task? → A: Reject empty/whitespace-only titles with error message "Title cannot be empty" and re-prompt for valid input
- Q: How should the system respond to invalid menu selections? → A: Display error message "Invalid choice. Please select a valid option." and re-display the menu
- Q: How should the system handle invalid task ID inputs (non-numeric, negative, zero)? → A: Display error message "Invalid ID. Please enter a valid task number." and re-prompt for input
- Q: Should there be maximum length limits for titles and descriptions? → A: Set maximum lengths: title 200 characters, description 1000 characters; reject with error and re-prompt if exceeded

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add and View Tasks (Priority: P1)

As a user, I want to add new tasks with titles and descriptions, then immediately view them in a list, so I can track what needs to be done.

**Why this priority**: This is the core value proposition - users must be able to create and see tasks. Without this, the application has no purpose. This represents the absolute minimum viable product.

**Independent Test**: Can be fully tested by launching the app, adding 2-3 tasks with different titles and descriptions, displaying the task list, and verifying all tasks appear with their details and unique IDs.

**Acceptance Scenarios**:

1. **Given** the app is launched, **When** I select "add task" and provide a title "Buy groceries" and description "Milk, eggs, bread", **Then** the task is created with a unique ID and I receive confirmation
2. **Given** I have added 3 tasks, **When** I select "view all tasks", **Then** all 3 tasks are displayed with their IDs, titles, descriptions, and completion status (incomplete by default)
3. **Given** the task list is empty, **When** I select "view all tasks", **Then** I see a message indicating no tasks exist
4. **Given** I'm adding a task, **When** I provide a title but leave the description empty, **Then** the task is created with just the title and an empty description

---

### User Story 2 - Mark Tasks Complete/Incomplete (Priority: P2)

As a user, I want to mark tasks as complete or incomplete, so I can track my progress and distinguish between finished and pending work.

**Why this priority**: Tracking completion status is essential for task management. This builds directly on P1 by adding state management, making the app genuinely useful rather than just a list.

**Independent Test**: Can be fully tested by adding 2 tasks, marking one as complete, viewing the list to verify status indicators differ, then marking it incomplete again to verify the toggle behavior.

**Acceptance Scenarios**:

1. **Given** I have a task with ID 1 that is incomplete, **When** I select "mark complete" and provide ID 1, **Then** the task status changes to complete and confirmation is displayed
2. **Given** I have a task with ID 2 that is complete, **When** I select "mark incomplete" and provide ID 2, **Then** the task status changes to incomplete
3. **Given** I view all tasks, **When** tasks have different completion statuses, **Then** I can clearly distinguish complete from incomplete tasks (e.g., via "[X]" vs "[ ]" or "✓" vs " ")
4. **Given** I try to mark a non-existent task ID as complete, **When** I provide an invalid ID, **Then** I receive an error message indicating the task doesn't exist

---

### User Story 3 - Update Task Details (Priority: P3)

As a user, I want to update the title and/or description of existing tasks, so I can correct mistakes or add more information as my understanding of the task evolves.

**Why this priority**: While useful, task editing is not essential for basic task tracking. Users can work around missing edit functionality by deleting and re-adding tasks. This is a quality-of-life improvement.

**Independent Test**: Can be fully tested by adding a task, updating its title, verifying the change, then updating its description, and confirming both updates persist in the task list view.

**Acceptance Scenarios**:

1. **Given** I have a task with ID 1 with title "Buy stuff" and description "Things", **When** I select "update task", provide ID 1, and change the title to "Buy groceries", **Then** the task title is updated and confirmation is displayed
2. **Given** I have a task with ID 2, **When** I update only the description (leaving title unchanged), **Then** only the description is modified and the title remains the same
3. **Given** I have a task with ID 3, **When** I update both title and description in one operation, **Then** both fields are updated successfully
4. **Given** I try to update a non-existent task ID, **When** I provide an invalid ID, **Then** I receive an error message indicating the task doesn't exist

---

### User Story 4 - Delete Tasks (Priority: P4)

As a user, I want to delete tasks by their ID, so I can remove tasks that are no longer relevant or were created by mistake.

**Why this priority**: Deletion is important but not critical for the initial workflow. Users can leave unwanted tasks marked as incomplete or work around deletion by restarting the app (since storage is in-memory). This is still valuable for maintaining a clean task list.

**Independent Test**: Can be fully tested by adding 3 tasks, deleting one by ID, viewing the list to confirm it's gone, verifying the count decreased, and attempting to delete the same ID again to confirm proper error handling.

**Acceptance Scenarios**:

1. **Given** I have a task with ID 1, **When** I select "delete task" and provide ID 1, **Then** the task is permanently removed from the list and confirmation is displayed
2. **Given** I have 5 tasks, **When** I delete task ID 3, **Then** viewing all tasks shows only 4 tasks and task ID 3 is not present
3. **Given** I try to delete a non-existent task ID, **When** I provide an invalid ID, **Then** I receive an error message indicating the task doesn't exist
4. **Given** I delete the last remaining task, **When** I view all tasks, **Then** I see a message indicating no tasks exist

---

### User Story 5 - Exit Application (Priority: P5)

As a user, I want a clear way to exit the application, so I can cleanly terminate the session when I'm done managing tasks.

**Why this priority**: While technically necessary, exit functionality is the lowest priority as it's the simplest feature and users can always use Ctrl+C or close the terminal. This is more about polish than core functionality.

**Independent Test**: Can be fully tested by launching the app, selecting the exit option, and verifying the application terminates gracefully with an appropriate farewell message.

**Acceptance Scenarios**:

1. **Given** the app is running with the main menu displayed, **When** I select "exit" or "quit", **Then** the application terminates gracefully with a goodbye message
2. **Given** I have unsaved tasks in memory, **When** I exit the application, **Then** the app exits immediately without prompting (since persistence is not a feature)

---

### Edge Cases

- **Invalid menu choice**: System displays "Invalid choice. Please select a valid option." and re-displays the menu
- **Empty title**: System rejects with error "Title cannot be empty" and re-prompts for valid input
- **Invalid task ID input** (non-numeric, negative, or zero): System displays "Invalid ID. Please enter a valid task number." and re-prompts for input
- **Text length limits**: Titles exceeding 200 characters rejected with "Title too long (max 200 characters)"; descriptions exceeding 1000 characters rejected with "Description too long (max 1000 characters)"
- What happens when tasks reach a very large ID number (e.g., ID 10000)?
- What happens when the user presses Ctrl+C or sends SIGINT while the app is running?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a command-line interface with a numbered menu displaying all available operations
- **FR-002**: System MUST allow users to add a new task by providing a title (required, non-empty, whitespace trimmed, maximum 200 characters) and description (optional, maximum 1000 characters). Empty or whitespace-only titles MUST be rejected with error message "Title cannot be empty". Titles exceeding 200 characters MUST be rejected with error message "Title too long (max 200 characters)". Descriptions exceeding 1000 characters MUST be rejected with error message "Description too long (max 1000 characters)". User MUST be re-prompted after validation errors
- **FR-003**: System MUST assign each new task a unique, auto-incrementing integer ID starting from 1
- **FR-004**: System MUST store all tasks in memory during the application session
- **FR-005**: System MUST display all tasks in a list format showing ID, title, description (truncated if long), and completion status
- **FR-006**: System MUST allow users to mark any task as complete by providing its ID
- **FR-007**: System MUST allow users to mark any task as incomplete by providing its ID
- **FR-008**: System MUST allow users to update a task's title and/or description by providing its ID. Updated titles and descriptions MUST follow the same validation rules as FR-002 (title max 200 characters, description max 1000 characters)
- **FR-009**: System MUST allow users to delete a task by providing its ID
- **FR-010**: System MUST display clear status indicators distinguishing complete tasks from incomplete tasks
- **FR-011**: System MUST validate that task IDs exist before performing operations (update, delete, mark complete/incomplete). System MUST validate that task ID input is a positive integer; non-numeric, negative, or zero values MUST be rejected with error message "Invalid ID. Please enter a valid task number." and re-prompt for input
- **FR-012**: System MUST display appropriate error messages when users provide invalid input (non-existent IDs, invalid menu choices, empty required fields). For invalid menu choices, system MUST display "Invalid choice. Please select a valid option." and re-display the menu
- **FR-013**: System MUST provide a graceful exit option that terminates the application
- **FR-014**: System MUST display the main menu after each operation completes, allowing continuous task management
- **FR-015**: System MUST NOT persist tasks to disk, database, or any external storage
- **FR-016**: System MUST be implemented as a proper Python package under the `/src` directory with a clear entry point

### Key Entities

- **Task**: Represents a single todo item with the following attributes:
  - **ID**: Unique auto-incrementing integer identifier (starting from 1)
  - **Title**: Short text describing the task (required, string, 1-200 characters after whitespace trimming)
  - **Description**: Longer text providing additional details (optional, string, can be empty, maximum 1000 characters)
  - **Completed**: Boolean flag indicating whether the task is complete (defaults to False/incomplete)

- **TaskManager**: Manages the collection of tasks and provides operations:
  - Stores tasks in memory (list or dictionary structure)
  - Provides methods for add, delete, update, view, mark complete/incomplete
  - Manages ID generation and uniqueness
  - Validates task existence before operations

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task and see it appear in the task list within 3 seconds of providing input
- **SC-002**: Users can complete all five basic operations (add, view, update, delete, mark complete/incomplete) without encountering crashes or unhandled exceptions
- **SC-003**: The application correctly maintains task state in memory throughout the entire session, with no data loss between operations
- **SC-004**: Users receive clear, understandable feedback for all operations, including success confirmations and error messages for invalid inputs
- **SC-005**: The application handles at least 100 tasks in memory without performance degradation (operations complete within 3 seconds)
- **SC-006**: 100% of invalid inputs (non-existent IDs, invalid menu choices, empty required fields) result in clear error messages rather than crashes
- **SC-007**: The codebase demonstrates clean code principles: proper separation of concerns, meaningful naming, type hints, and follows Python best practices
- **SC-008**: The repository includes README.md with setup/run instructions and CLAUDE.md with Claude Code usage guidance

### Assumptions

- **Input method**: Users interact via standard input/output (input() and print()) without advanced CLI features
- **ID assignment**: IDs are assigned sequentially starting from 1 and increment by 1 for each new task
- **Memory capacity**: The system assumes reasonable task counts (< 10,000) that fit comfortably in available RAM
- **Session scope**: All tasks exist only for the duration of one application session; restarting the app starts with an empty task list
- **Single user**: Only one user operates the application at a time (no concurrent access)
- **Text encoding**: All text input/output uses UTF-8 encoding
- **Menu-driven interface**: Users navigate via numbered menu options rather than command-line arguments or flags
- **Display format**: Task list displays all tasks in a simple text format (no tables, colors, or fancy formatting required)

### Non-Functional Requirements

- **NFR-001**: Application MUST be compatible with Python 3.13+
- **NFR-002**: Application MUST use only Python standard library (no external dependencies)
- **NFR-003**: Application MUST run on Windows, macOS, and Linux without modification
- **NFR-004**: Code MUST include Python type hints for all function signatures
- **NFR-005**: Code MUST follow PEP 8 style guidelines
- **NFR-006**: All operations MUST complete within 3 seconds under normal conditions (< 1000 tasks)

### Out of Scope

The following features are explicitly excluded from Phase I:

- Persistent storage (files, JSON, databases, CSV)
- Due dates, priorities, categories, tags, or subtasks
- Task sorting, filtering, or search functionality
- Undo/redo functionality
- Multi-user support or authentication
- Advanced CLI libraries (click, typer, rich, colorama)
- Unit tests (deferred to potential later phase)
- Error logging to files or external services
- Command-line arguments or flags (app is purely menu-driven)
- Task import/export functionality
- Task history or audit trail
