# API Contracts: Todo In-Memory Python Console App

**Feature**: 001-todo-basic-functionality
**Date**: 2026-01-02
**Purpose**: Define interface contracts between modules

## Overview

This directory contains the interface contracts for the todo console app. Since this is a CLI application (not a web API), these contracts define the interfaces between internal Python modules rather than HTTP endpoints.

## Module Interfaces

### models.py → Task Dataclass

**Public Interface**:

```python
@dataclass
class Task:
    """Represents a single todo task.

    Attributes:
        id: Unique positive integer identifier
        title: Task title (1-200 chars, non-empty)
        description: Task description (0-1000 chars)
        completed: Whether task is completed
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

**Contract**:
- Task objects are immutable after creation (except `completed` field)
- All validation occurs in `__post_init__`
- Invalid data raises `ValueError` with descriptive message
- Title is always stripped of whitespace
- ID is always positive

---

### manager.py → TaskManager Class

**Public Interface**:

```python
class TaskManager:
    """Manages todo tasks with CRUD operations."""

    def __init__(self) -> None:
        """Initialize empty task manager."""
        ...

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task.

        Args:
            title: Task title (will be stripped, 1-200 chars)
            description: Optional description (0-1000 chars)

        Returns:
            Created Task object with auto-assigned ID

        Raises:
            ValueError: If title is empty or too long
            ValueError: If description is too long
        """
        ...

    def get_task(self, task_id: int) -> Task | None:
        """Get task by ID.

        Args:
            task_id: Task ID to retrieve

        Returns:
            Task object if found, None otherwise
        """
        ...

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks.

        Returns:
            List of all tasks (empty list if none)
            Order is not guaranteed
        """
        ...

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None
    ) -> Task:
        """Update task fields.

        Args:
            task_id: Task ID to update
            title: New title (optional, will be stripped)
            description: New description (optional)

        Returns:
            Updated Task object

        Raises:
            ValueError: If task not found
            ValueError: If validation fails
        """
        ...

    def delete_task(self, task_id: int) -> bool:
        """Delete task by ID.

        Args:
            task_id: Task ID to delete

        Returns:
            True if deleted, False if not found
        """
        ...

    def mark_complete(self, task_id: int) -> Task:
        """Mark task as complete.

        Args:
            task_id: Task ID to mark complete

        Returns:
            Updated Task object

        Raises:
            ValueError: If task not found
        """
        ...

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark task as incomplete.

        Args:
            task_id: Task ID to mark incomplete

        Returns:
            Updated Task object

        Raises:
            ValueError: If task not found
        """
        ...
```

**Contract**:
- TaskManager methods never return invalid Task objects
- All validation errors raise `ValueError` with user-friendly messages
- IDs are auto-assigned sequentially starting from 1
- IDs are never reused after deletion
- All methods are thread-safe for single-threaded use (no locking needed)
- Methods that modify state return the modified object

---

### validators.py → Validation Functions

**Public Interface**:

```python
def validate_title(title: str) -> str:
    """Validate and normalize task title.

    Args:
        title: Raw title input from user

    Returns:
        Normalized title (whitespace stripped)

    Raises:
        ValueError: "Title cannot be empty" if empty
        ValueError: "Title too long (max 200 characters)" if > 200 chars
    """
    ...

def validate_description(description: str) -> str:
    """Validate task description.

    Args:
        description: Description input from user

    Returns:
        Description unchanged (no normalization)

    Raises:
        ValueError: "Description too long (max 1000 characters)" if > 1000 chars
    """
    ...

def validate_task_id(task_id_input: str) -> int:
    """Validate and parse task ID from user input.

    Args:
        task_id_input: Raw user input (string)

    Returns:
        Task ID as positive integer

    Raises:
        ValueError: "Invalid ID. Please enter a valid task number." if invalid
    """
    ...
```

**Contract**:
- All validators raise `ValueError` with exact error messages specified in spec
- Validators are pure functions (no side effects)
- Error messages match specification exactly (FR-012)

---

### ui.py → User Interface Functions

**Public Interface**:

```python
def run_app() -> None:
    """Main application entry point. Runs until user exits."""
    ...

def display_menu() -> None:
    """Display main menu options."""
    ...

def get_menu_choice() -> int:
    """Get and validate menu choice from user.

    Returns:
        Valid menu choice (1-7)

    Note:
        Continues prompting until valid choice received
    """
    ...

def display_tasks(tasks: list[Task]) -> None:
    """Display list of tasks.

    Args:
        tasks: List of Task objects to display

    Note:
        Displays "No tasks exist" if list is empty
    """
    ...

def get_task_input() -> tuple[str, str]:
    """Get title and description from user for new task.

    Returns:
        Tuple of (title, description)

    Note:
        Validates input and re-prompts on errors
    """
    ...

def get_task_id() -> int:
    """Get task ID from user.

    Returns:
        Valid task ID (positive integer)

    Note:
        Validates input and re-prompts on errors
    """
    ...

def get_update_input() -> tuple[int, str | None, str | None]:
    """Get task ID and optional new title/description.

    Returns:
        Tuple of (task_id, new_title_or_None, new_description_or_None)

    Note:
        Validates all inputs and re-prompts on errors
    """
    ...

def display_success(message: str) -> None:
    """Display success message to user."""
    ...

def display_error(message: str) -> None:
    """Display error message to user."""
    ...
```

**Contract**:
- UI functions handle all user interaction (input/output)
- UI functions catch all exceptions and display user-friendly messages
- UI functions re-prompt on validation errors (never crash)
- UI functions use exact error messages from specification (FR-012)
- `run_app()` is the single entry point, called from `__main__.py`

---

## Error Contract

**All modules must follow this error handling contract**:

### Error Messages (must match specification exactly)

| Error Condition | Exact Error Message | Where Raised |
|----------------|---------------------|--------------|
| Empty title | `"Title cannot be empty"` | validators, manager |
| Title too long | `"Title too long (max 200 characters)"` | validators, manager |
| Description too long | `"Description too long (max 1000 characters)"` | validators, manager |
| Invalid ID input | `"Invalid ID. Please enter a valid task number."` | validators |
| Task not found | `"Task with ID {id} does not exist."` | manager |
| Invalid menu | `"Invalid choice. Please select a valid option."` | ui |

### Exception Types

- **ValueError**: All validation errors and business logic errors
- **KeyboardInterrupt**: User Ctrl+C (caught at top level, exit gracefully)
- **Other exceptions**: Unexpected errors (caught at UI layer, display generic message)

### Error Handling Flow

```
User Input
   ↓
Validation (validators.py)
   ↓ ValueError
   ↓
Business Logic (manager.py)
   ↓ ValueError
   ↓
UI Layer (ui.py) ← catches all exceptions
   ↓
Display error message
   ↓
Re-prompt user
```

---

## Data Flow Contract

### Add Task Flow

```
ui.get_task_input()
   → Returns (title, description) after validation
      ↓
manager.add_task(title, description)
   → Creates Task with auto-assigned ID
   → Stores in memory
   → Returns Task object
      ↓
ui.display_success("Task added successfully")
```

### View Tasks Flow

```
manager.get_all_tasks()
   → Returns list[Task]
      ↓
ui.display_tasks(tasks)
   → Formats and prints each task
   → Shows completion status
   → Shows "No tasks exist" if empty
```

### Update Task Flow

```
ui.get_update_input()
   → Returns (task_id, new_title, new_description)
      ↓
manager.update_task(task_id, new_title, new_description)
   → Validates inputs
   → Updates task
   → Returns updated Task
      ↓
ui.display_success("Task updated successfully")
```

### Mark Complete/Incomplete Flow

```
ui.get_task_id()
   → Returns validated task_id
      ↓
manager.mark_complete(task_id) or manager.mark_incomplete(task_id)
   → Finds task
   → Updates completed field
   → Returns updated Task
      ↓
ui.display_success("Task marked as complete/incomplete")
```

### Delete Task Flow

```
ui.get_task_id()
   → Returns validated task_id
      ↓
manager.delete_task(task_id)
   → Removes task from storage
   → Returns True/False
      ↓
ui.display_success("Task deleted") or ui.display_error("Task not found")
```

---

## Type Contracts

**All modules must use type hints for all public functions**:

```python
# Good (follows contract)
def add_task(self, title: str, description: str = "") -> Task:
    ...

# Bad (violates contract)
def add_task(self, title, description=""):  # No type hints
    ...
```

**Python version compatibility**:
- Use Python 3.13+ type syntax
- Use `list[Task]` not `List[Task]` (PEP 585)
- Use `dict[int, Task]` not `Dict[int, Task]` (PEP 585)
- Use `str | None` not `Optional[str]` (PEP 604)

---

## Testing Contract

**Manual testing must verify**:

1. **Interface correctness**: All public functions exist with correct signatures
2. **Error messages**: Match specification exactly
3. **Type safety**: Type hints present and correct
4. **Behavior**: Each function behaves as documented
5. **Edge cases**: Empty lists, non-existent IDs, validation boundaries

**Test checklist** (to be executed during implementation phase):
- [ ] Create task with valid inputs → success
- [ ] Create task with empty title → correct error message
- [ ] Create task with 201-char title → correct error message
- [ ] Create task with 1001-char description → correct error message
- [ ] Get non-existent task → returns None
- [ ] Update non-existent task → correct error message
- [ ] Delete non-existent task → returns False
- [ ] Mark complete non-existent task → correct error message
- [ ] View empty task list → "No tasks exist" message
- [ ] All operations handle 100+ tasks without performance issues

---

## Module Dependencies

```
__main__.py
   ↓
ui.py
   ↓
manager.py ← uses validators.py
   ↓
models.py
```

**Dependency Rules**:
- No circular dependencies
- Lower layers don't import upper layers
- models.py has no dependencies (bottom layer)
- ui.py orchestrates but doesn't contain business logic
- manager.py contains all business logic
- validators.py is a pure utility module (no state)

---

## Immutability Contract

**Task ID immutability**:
- Once assigned, a Task's `id` field NEVER changes
- IDs are never reused after deletion
- UI never allows user to set/change IDs

**TaskManager state**:
- Internal `_tasks` dict is private (not accessed directly)
- All access goes through public methods
- `_next_id` counter only increments, never decrements

---

## Performance Contract

**All operations must complete within 3 seconds** (NFR-006):
- Add task: < 1ms
- Get task by ID: < 1ms
- Get all tasks: < 10ms (for 1000 tasks)
- Update task: < 1ms
- Delete task: < 1ms
- Mark complete/incomplete: < 1ms

**Memory usage** (for 1000 tasks):
- Total: < 1 MB
- No memory leaks (tasks are deleted when app exits)

---

## Compatibility Contract

**Platform compatibility** (NFR-003):
- Works on Windows, macOS, Linux
- Uses only cross-platform Python standard library
- No platform-specific code paths
- Uses UTF-8 encoding for all text (NFR implied from spec)

**Python version** (NFR-001):
- Requires Python 3.13+
- Uses modern type hints (PEP 604, PEP 585)
- No deprecated features
