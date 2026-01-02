# Data Model: Todo In-Memory Python Console App

**Feature**: 001-todo-basic-functionality
**Date**: 2026-01-02
**Purpose**: Define data entities, their attributes, relationships, and validation rules

## Entities

### Task

**Description**: Represents a single todo item with title, description, and completion status.

**Attributes**:

| Attribute | Type | Required | Default | Constraints | Description |
|-----------|------|----------|---------|-------------|-------------|
| `id` | `int` | Yes | Auto-generated | Unique, positive integer, auto-incrementing starting from 1 | Unique identifier for the task |
| `title` | `str` | Yes | None | Non-empty after whitespace trimming, 1-200 characters | Short description of the task |
| `description` | `str` | No | `""` (empty string) | 0-1000 characters | Detailed information about the task |
| `completed` | `bool` | Yes | `False` | Boolean value | Indicates whether the task is completed |

**Validation Rules**:

1. **ID Validation** (FR-003, FR-011):
   - Must be a positive integer (> 0)
   - Auto-assigned by system, never set by user
   - Unique across all tasks
   - Sequential increment (1, 2, 3, ...)
   - Never reused after task deletion

2. **Title Validation** (FR-002, FR-008):
   - **Required**: Cannot be None or empty string after whitespace trimming
   - **Whitespace**: Leading/trailing whitespace must be stripped
   - **Empty Check**: After stripping, must contain at least 1 character
   - **Length**: Maximum 200 characters after stripping
   - **Error Messages**:
     - Empty/whitespace-only: "Title cannot be empty"
     - Exceeds 200 chars: "Title too long (max 200 characters)"
   - **Action on Error**: Re-prompt user for valid input

3. **Description Validation** (FR-002, FR-008):
   - **Optional**: Can be empty string
   - **Length**: Maximum 1000 characters
   - **Error Message**: "Description too long (max 1000 characters)"
   - **Action on Error**: Re-prompt user for valid input
   - **Whitespace**: No automatic trimming (preserve formatting)

4. **Completed Validation**:
   - Must be boolean (`True` or `False`)
   - Defaults to `False` on creation
   - Can be toggled via mark complete/incomplete operations

**State Transitions**:

```
[Created] ──────────────────────> [Exists, completed=False]
                                          │
                                          │ Mark Complete
                                          ↓
                                   [Exists, completed=True]
                                          │
                                          │ Mark Incomplete
                                          ↓
                                   [Exists, completed=False]
                                          │
                                          │ Update
                                          ↓
                                   [Exists, modified fields]
                                          │
                                          │ Delete
                                          ↓
                                      [Deleted]
```

**Invariants**:
- Once created, a Task always has a valid `id` (positive integer)
- Title is never empty or whitespace-only
- Title never exceeds 200 characters
- Description never exceeds 1000 characters
- Completed is always a boolean

**Python Implementation**:

```python
from dataclasses import dataclass

@dataclass
class Task:
    """Represents a single todo task."""
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        """Validate task attributes after initialization."""
        if self.id <= 0:
            raise ValueError("Task ID must be a positive integer")
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty")
        if len(self.title) > 200:
            raise ValueError("Title too long (max 200 characters)")
        if len(self.description) > 1000:
            raise ValueError("Description too long (max 1000 characters)")
```

---

### TaskManager

**Description**: Manages the collection of tasks and provides CRUD operations. Acts as the central business logic layer.

**Attributes**:

| Attribute | Type | Description |
|-----------|------|-------------|
| `_tasks` | `dict[int, Task]` | Internal storage mapping task IDs to Task objects |
| `_next_id` | `int` | Counter for generating unique task IDs, starts at 1 |

**Operations**:

#### 1. add_task(title: str, description: str = "") -> Task

**Purpose**: Create a new task with given title and description

**Preconditions**:
- Title must pass validation (non-empty, ≤ 200 chars)
- Description must pass validation (≤ 1000 chars)

**Process**:
1. Validate title and description
2. Assign `_next_id` as task ID
3. Create Task object with `completed=False`
4. Store in `_tasks` dict
5. Increment `_next_id`
6. Return created Task

**Postconditions**:
- New task exists in storage
- Task has unique ID
- `_next_id` incremented
- Task is incomplete by default

**Returns**: `Task` object

**Raises**: `ValueError` if validation fails

---

#### 2. get_task(task_id: int) -> Task | None

**Purpose**: Retrieve a task by its ID

**Preconditions**:
- `task_id` must be positive integer

**Process**:
1. Validate task_id is positive integer
2. Look up in `_tasks` dict
3. Return Task if found, None otherwise

**Postconditions**: None (read-only operation)

**Returns**: `Task` object if found, `None` otherwise

---

#### 3. get_all_tasks() -> list[Task]

**Purpose**: Retrieve all tasks in storage

**Preconditions**: None

**Process**:
1. Convert `_tasks.values()` to list
2. Return list (order not guaranteed)

**Postconditions**: None (read-only operation)

**Returns**: `list[Task]` (empty list if no tasks)

---

#### 4. update_task(task_id: int, title: str | None = None, description: str | None = None) -> Task

**Purpose**: Update title and/or description of an existing task

**Preconditions**:
- Task with `task_id` must exist
- If title provided, must pass validation
- If description provided, must pass validation

**Process**:
1. Validate task_id
2. Get task from storage (error if not found)
3. If title provided, validate and update
4. If description provided, validate and update
5. Return updated Task

**Postconditions**:
- Task fields updated as specified
- Other fields unchanged
- Completed status unchanged

**Returns**: Updated `Task` object

**Raises**:
- `ValueError` if task not found
- `ValueError` if validation fails

---

#### 5. delete_task(task_id: int) -> bool

**Purpose**: Permanently remove a task from storage

**Preconditions**:
- Task with `task_id` must exist

**Process**:
1. Validate task_id
2. Check if task exists
3. Remove from `_tasks` dict
4. Return True if deleted, False if not found

**Postconditions**:
- Task no longer exists in storage
- Task ID is never reused

**Returns**: `bool` (True if deleted, False if not found)

---

#### 6. mark_complete(task_id: int) -> Task

**Purpose**: Mark a task as completed

**Preconditions**:
- Task with `task_id` must exist

**Process**:
1. Validate task_id
2. Get task from storage (error if not found)
3. Set `task.completed = True`
4. Return updated Task

**Postconditions**:
- Task's completed status is True

**Returns**: Updated `Task` object

**Raises**: `ValueError` if task not found

---

#### 7. mark_incomplete(task_id: int) -> Task

**Purpose**: Mark a task as incomplete

**Preconditions**:
- Task with `task_id` must exist

**Process**:
1. Validate task_id
2. Get task from storage (error if not found)
3. Set `task.completed = False`
4. Return updated Task

**Postconditions**:
- Task's completed status is False

**Returns**: Updated `Task` object

**Raises**: `ValueError` if task not found

---

**Python Implementation**:

```python
class TaskManager:
    """Manages todo tasks with CRUD operations."""

    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task."""
        # Validation happens in Task.__post_init__
        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description,
            completed=False
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task | None:
        """Get task by ID."""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks."""
        return list(self._tasks.values())

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None
    ) -> Task:
        """Update task fields."""
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist.")

        if title is not None:
            if not title.strip():
                raise ValueError("Title cannot be empty")
            if len(title) > 200:
                raise ValueError("Title too long (max 200 characters)")
            task.title = title.strip()

        if description is not None:
            if len(description) > 1000:
                raise ValueError("Description too long (max 1000 characters)")
            task.description = description

        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete task by ID."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: int) -> Task:
        """Mark task as complete."""
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist.")
        task.completed = True
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark task as incomplete."""
        task = self.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with ID {task_id} does not exist.")
        task.completed = False
        return task
```

---

## Relationships

**No relationships**: This is a flat data model with a single entity (Task). Tasks are independent and have no relationships to other entities.

**Future considerations** (out of scope for Phase I):
- Task → Category (many-to-one)
- Task → Tag (many-to-many)
- Task → Subtask (one-to-many)
- Task → User (many-to-one for multi-user support)

---

## Storage Strategy

**In-Memory Storage** (FR-004, FR-015):
- All tasks stored in Python dict: `dict[int, Task]`
- Key: task ID (int)
- Value: Task object
- No persistence to disk, database, or external storage
- Data lost when application terminates

**Design Rationale**:
- **Performance**: O(1) lookup, insert, delete by ID
- **Simplicity**: No serialization, no file I/O, no database setup
- **Spec Compliance**: FR-015 explicitly prohibits persistence
- **Constitution Compliance**: Phase I focuses on in-memory storage only

**Data Lifecycle**:
```
App Start → Initialize empty TaskManager → CRUD operations in memory → App Exit → Data discarded
```

---

## Validation Functions

**Purpose**: Centralized validation logic to maintain consistency

**Module**: `validators.py`

### validate_title(title: str) -> str

**Purpose**: Validate and normalize task title

**Process**:
1. Strip leading/trailing whitespace
2. Check if empty after stripping
3. Check length ≤ 200 characters
4. Return normalized title

**Returns**: Normalized title (stripped)

**Raises**:
- `ValueError("Title cannot be empty")` if empty
- `ValueError("Title too long (max 200 characters)")` if too long

---

### validate_description(description: str) -> str

**Purpose**: Validate task description

**Process**:
1. Check length ≤ 1000 characters
2. Return description unchanged (no stripping)

**Returns**: Description (unchanged)

**Raises**:
- `ValueError("Description too long (max 1000 characters)")` if too long

---

### validate_task_id(task_id_input: str) -> int

**Purpose**: Validate and parse task ID from user input

**Process**:
1. Check if input is numeric
2. Convert to integer
3. Check if positive (> 0)
4. Return integer ID

**Returns**: Task ID as integer

**Raises**:
- `ValueError("Invalid ID. Please enter a valid task number.")` if invalid

---

**Python Implementation**:

```python
def validate_title(title: str) -> str:
    """Validate and normalize task title."""
    normalized = title.strip()
    if not normalized:
        raise ValueError("Title cannot be empty")
    if len(normalized) > 200:
        raise ValueError("Title too long (max 200 characters)")
    return normalized

def validate_description(description: str) -> str:
    """Validate task description."""
    if len(description) > 1000:
        raise ValueError("Description too long (max 1000 characters)")
    return description

def validate_task_id(task_id_input: str) -> int:
    """Validate and parse task ID from user input."""
    try:
        task_id = int(task_id_input)
        if task_id <= 0:
            raise ValueError
        return task_id
    except ValueError:
        raise ValueError("Invalid ID. Please enter a valid task number.")
```

---

## Error Handling

**Standard Error Messages** (FR-012):

| Error Condition | Error Message | Action |
|----------------|---------------|--------|
| Empty title | "Title cannot be empty" | Re-prompt for title |
| Title too long | "Title too long (max 200 characters)" | Re-prompt for title |
| Description too long | "Description too long (max 1000 characters)" | Re-prompt for description |
| Invalid task ID input | "Invalid ID. Please enter a valid task number." | Re-prompt for ID |
| Task not found | "Task with ID {id} does not exist." | Display error, return to menu |
| Invalid menu choice | "Invalid choice. Please select a valid option." | Re-display menu |

**Exception Strategy**:
- Use `ValueError` for validation errors
- Catch exceptions at UI layer
- Display user-friendly error messages
- Re-prompt user after errors
- Never crash on invalid input

---

## Data Integrity

**Guarantees**:
1. **ID Uniqueness**: No two tasks ever have the same ID
2. **ID Monotonicity**: IDs always increment (1, 2, 3, ...), never decrease
3. **No Null States**: All Task attributes always have valid values
4. **Immutable IDs**: Task IDs never change after creation
5. **Validation Always Enforced**: No invalid data can enter the system

**Enforcement Mechanisms**:
- Validation in Task `__post_init__`
- Validation in TaskManager methods
- Type hints for static analysis
- Centralized validators module

---

## Performance Characteristics

**Time Complexity**:
- Add task: O(1)
- Get task by ID: O(1)
- Get all tasks: O(n) where n = number of tasks
- Update task: O(1) lookup + O(1) update
- Delete task: O(1)
- Mark complete/incomplete: O(1)

**Space Complexity**:
- Total: O(n) where n = number of tasks
- Per task: ~200 bytes (int + 2 strings + bool)

**Scalability**:
- Target: 100 tasks minimum (SC-005)
- Performance guaranteed: < 1000 tasks (NFR-006)
- Expected memory: < 200 KB for 1000 tasks
