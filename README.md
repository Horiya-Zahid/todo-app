# Todo Console App - Phase I: Basic Functionality

A simple, in-memory todo application for the command line built with Python 3.13+.

## Description

This console application provides basic task management functionality including:
- Add tasks with title and description
- View all tasks with completion status
- Update task details
- Mark tasks as complete or incomplete
- Delete tasks
- Exit application

**Important**: This is Phase I with in-memory storage only. All data is lost when the application terminates.

## Requirements

- Python 3.13 or higher
- No external dependencies (uses Python standard library only)

## Installation

No installation required. Simply clone the repository:

```bash
git clone <repository-url>
cd todo-console-app
```

## Usage

Run the application from the project root directory:

```bash
python -m src.todo_app
```

### Menu Options

The application presents a numbered menu with the following options:

1. **Add new task** - Create a task with a title and optional description
2. **View all tasks** - Display all tasks with their IDs, titles, descriptions, and completion status
3. **Update task** - Modify the title and/or description of an existing task
4. **Mark task complete** - Mark a task as completed
5. **Mark task incomplete** - Mark a task as incomplete (toggle back from complete)
6. **Delete task** - Permanently remove a task
7. **Exit** - Quit the application

### Input Validation

- **Title**: Required, 1-200 characters (whitespace is trimmed)
- **Description**: Optional, 0-1000 characters
- **Task ID**: Must be a positive integer corresponding to an existing task

The application will re-prompt you if validation fails with a clear error message.

### Example Session

```
Welcome to Todo Manager!

=== Todo Manager ===
1. Add new task
2. View all tasks
3. Update task
4. Mark task complete
5. Mark task incomplete
6. Delete task
7. Exit

Enter your choice: 1
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread

✓ Task added successfully with ID 1.

=== Todo Manager ===
...
Enter your choice: 2

=== Your Tasks ===

[ ] Task ID: 1
Title: Buy groceries
Description: Milk, eggs, bread

=== Todo Manager ===
...
Enter your choice: 4
Enter task ID: 1

✓ Task 1 marked as complete.
```

## Project Structure

```
src/
└── todo_app/
    ├── __init__.py      # Package initialization
    ├── __main__.py      # Entry point
    ├── models.py        # Task dataclass
    ├── validators.py    # Input validation
    ├── manager.py       # Business logic
    └── ui.py            # User interface
```

## Development

This project follows Spec-Driven Development (SDD) using the Spec-Kit Plus workflow:

- **Specification**: `specs/001-todo-basic-functionality/spec.md`
- **Implementation Plan**: `specs/001-todo-basic-functionality/plan.md`
- **Task Breakdown**: `specs/001-todo-basic-functionality/tasks.md`
- **Claude Code Guidance**: `CLAUDE.md`

## Constraints (Phase I)

- In-memory storage only (no persistence to disk or database)
- CLI only (no GUI or web interface)
- Python 3.13+ standard library only (no external dependencies)
- Manual testing only (no automated unit tests in Phase I)

## Future Phases

Planned features for future phases include:
- Persistent storage (file or database)
- Task priorities, categories, and tags
- Due dates and reminders
- Search and filter capabilities
- Undo/redo functionality

## License

See project license file.

## Contributing

This project is part of the Spec-Kit Plus evaluation process. See `CLAUDE.md` for guidance on working with Claude Code.
