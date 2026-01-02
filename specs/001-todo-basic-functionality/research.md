# Research: Todo In-Memory Python Console App Architecture

**Feature**: 001-todo-basic-functionality
**Date**: 2026-01-02
**Purpose**: Document architectural decisions and research findings for implementation planning

## Architecture Decisions

### Decision 1: Task Representation

**Decision**: Use Python `dataclass` for Task entity

**Rationale**:
- **Type Safety**: Dataclasses provide built-in type hints and runtime validation
- **Simplicity**: Minimal boilerplate compared to traditional classes
- **Immutability Options**: Can use `frozen=True` if needed for future enhancements
- **Standard Library**: Part of Python standard library (no external dependencies)
- **IDE Support**: Excellent autocomplete and type checking in modern IDEs
- **Readable**: Clear, declarative syntax makes code intent obvious

**Alternatives Considered**:
1. **Traditional Class**: More verbose, requires manual `__init__`, `__repr__`, `__eq__` methods. Rejected because it adds unnecessary boilerplate for a simple data structure.
2. **Dictionary**: Most flexible but no type safety, prone to typos, poor IDE support. Rejected because it sacrifices maintainability and clarity for minimal gain.
3. **NamedTuple**: Immutable and lightweight but lacks default values and is harder to extend. Rejected because we need mutability for the `completed` field.

**Implementation Notes**:
```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
```

---

### Decision 2: Task Identification

**Decision**: Use incremental integer ID (starting from 1)

**Rationale**:
- **Human Readability**: Users can easily reference tasks by simple numbers (1, 2, 3)
- **Simplicity**: Trivial to implement with a counter
- **Spec Compliance**: FR-003 explicitly requires "unique, auto-incrementing integer ID starting from 1"
- **CLI-Friendly**: Short IDs are easier to type in a command-line interface
- **No External Dependencies**: No need for UUID library or complexity

**Alternatives Considered**:
1. **UUID**: Guarantees global uniqueness and avoids ID collision issues. Rejected because:
   - In-memory storage means no concurrent access or distributed systems
   - UUIDs are long and unwieldy for CLI typing (e.g., "550e8400-e29b-41d4-a716-446655440000")
   - Adds unnecessary complexity for a single-user, single-session application
   - Violates the specification requirement

**Implementation Notes**:
- Maintain a simple counter that increments with each new task
- Counter starts at 1 and increments by 1
- IDs are never reused even after deletion (maintains audit trail clarity)

---

### Decision 3: User Interface Approach

**Decision**: Simple numbered menu-driven loop

**Rationale**:
- **Ease of Implementation**: Clear, straightforward control flow
- **User Clarity**: Numbered options eliminate ambiguity (no command syntax to learn)
- **Spec Compliance**: FR-001 requires "numbered menu displaying all available operations"
- **Error Handling**: Easy to validate input (just check if input is a valid menu number)
- **Accessibility**: No need to memorize commands or flags

**Alternatives Considered**:
1. **Free-Form Command Parsing**: More flexible for power users (e.g., "add Buy milk", "complete 3"). Rejected because:
   - Requires complex parsing logic (tokenization, command recognition)
   - More error-prone (ambiguous inputs, edge cases)
   - Violates specification which mandates numbered menu
   - Harder to test and maintain
   - Out of scope for Phase I (KISS principle)

**Implementation Notes**:
```
=== Todo Manager ===
1. Add new task
2. View all tasks
3. Update task
4. Mark task complete
5. Mark task incomplete
6. Delete task
7. Exit

Enter your choice:
```

---

### Decision 4: Code Organization

**Decision**: Multi-module package under `/src` with separation of concerns

**Structure**:
```
src/
├── todo_app/
│   ├── __init__.py
│   ├── __main__.py          # Entry point
│   ├── models.py            # Task dataclass
│   ├── manager.py           # TaskManager (business logic)
│   ├── ui.py                # CLI interface (display/input)
│   └── validators.py        # Input validation functions
```

**Rationale**:
- **Maintainability**: Clear separation makes code easier to understand and modify
- **Testability**: Each module can be tested independently
- **Spec Compliance**: FR-016 requires "proper Python package structure under the `/src` directory"
- **Constitution Compliance**: Adheres to Clean Code Principles (SRP, separation of concerns)
- **Scalability**: Easy to add new features in future phases without refactoring
- **Standard Practice**: Follows Python packaging best practices (PEP 518/660)

**Alternatives Considered**:
1. **Single File**: All code in one `app.py` file. Rejected because:
   - Violates specification requirement for "proper Python package structure"
   - Poor separation of concerns (UI, business logic, data model all mixed)
   - Harder to test individual components
   - Does not scale well for future enhancements
   - Violates constitution's Clean Code Principles

**Module Responsibilities**:
- `models.py`: Task dataclass definition only
- `manager.py`: TaskManager class handling all CRUD operations and business logic
- `ui.py`: All user interaction (menu display, input prompting, output formatting)
- `validators.py`: Input validation functions (title/description length, ID validation)
- `__main__.py`: Application entry point and main loop orchestration

---

### Decision 5: Entry Point

**Decision**: Use `__main__.py` module

**Rationale**:
- **Standard Python Pattern**: `python -m todo_app` is idiomatic for packages
- **Simplicity**: No need for setup.py console_scripts or entry_points configuration
- **Development Friendly**: Easy to run during development
- **Package-Relative Imports**: Works seamlessly with relative imports within package

**Alternatives Considered**:
1. **Console Script** (via setup.py/pyproject.toml entry_points): More user-friendly command name (e.g., `todo`). Rejected because:
   - Requires additional packaging configuration
   - Adds complexity for Phase I (can be added in later phases)
   - `python -m todo_app` is sufficient for evaluation and initial use
   - Follows "simplest viable change" principle

**Implementation Notes**:
```python
# src/todo_app/__main__.py
from .ui import run_app

if __name__ == "__main__":
    run_app()
```

---

## Testing Strategy

### Manual Validation Approach

**Phase I Testing**: Manual validation against specification success criteria (no automated unit tests per constitution)

**Test Coverage**:

1. **Functional Requirements (FR-001 through FR-016)**:
   - Verify each menu option works as specified
   - Test all CRUD operations (Create, Read, Update, Delete)
   - Validate completion status toggling

2. **Edge Cases** (from spec.md):
   - Empty task list: "No tasks exist" message
   - Invalid menu choice: Error message and menu re-display
   - Empty/whitespace-only title: Rejection with error
   - Title > 200 characters: Rejection with error
   - Description > 1000 characters: Rejection with error
   - Invalid task ID (non-numeric, negative, zero): Error and re-prompt
   - Non-existent task ID: "Task doesn't exist" error
   - Operations on deleted tasks: Proper error handling

3. **Success Criteria Validation** (SC-001 through SC-008):
   - SC-001: Task appears within 3 seconds
   - SC-002: No crashes during all five operations
   - SC-003: Data persists throughout session
   - SC-004: Clear feedback for all operations
   - SC-005: 100 tasks handled without performance issues
   - SC-006: All invalid inputs produce clear errors
   - SC-007: Code demonstrates clean code principles
   - SC-008: README.md and CLAUDE.md present and complete

4. **User Scenarios** (from spec.md):
   - Execute all acceptance scenarios for User Stories 1-5
   - Verify priority-ordered functionality works correctly

5. **Code Quality Review**:
   - Meaningful variable and function names
   - Type hints on all function signatures
   - Proper separation of concerns (models/manager/ui/validators)
   - No code duplication
   - Comments where logic isn't self-evident
   - PEP 8 compliance

6. **Repository Completeness**:
   - Constitution at `.specify/memory/constitution.md`
   - Spec at `specs/001-todo-basic-functionality/spec.md`
   - Plan at `specs/001-todo-basic-functionality/plan.md`
   - Tasks at `specs/001-todo-basic-functionality/tasks.md`
   - Source code under `/src/todo_app/`
   - `README.md` with setup and run instructions
   - `CLAUDE.md` with Claude Code guidance
   - Prompt History Records in `history/prompts/001-todo-basic-functionality/`

**Test Execution Workflow**:
1. Install Python 3.13+
2. Navigate to project root
3. Run: `python -m src.todo_app`
4. Execute each test case systematically
5. Document any failures or deviations from specification
6. Verify all success criteria are met before marking complete

---

## Technical Details

### Technology Stack
- **Language**: Python 3.13+
- **Dependencies**: Python standard library only (dataclasses, sys, os)
- **Deployment**: Not applicable (local console app)
- **Package Management**: None required (no external dependencies)

### Command Loop Flow

```
START
  ↓
Initialize TaskManager (empty)
  ↓
LOOP (while running):
  ↓
  Display menu
  ↓
  Get user choice
  ↓
  Validate choice
  ↓
  Is valid? ──NO──→ Display error, continue loop
  ↓ YES
  Execute operation (add/view/update/delete/mark/exit)
  ↓
  Is exit? ──YES──→ Display goodbye, TERMINATE
  ↓ NO
  Display result/confirmation
  ↓
  Continue loop
```

### Data Flow

**Add Task**:
```
User input (title, description)
  → Validators.validate_title()
  → Validators.validate_description()
  → TaskManager.add_task()
  → Create Task(id, title, desc, completed=False)
  → Store in memory (list/dict)
  → Return confirmation
  → UI displays success
```

**View Tasks**:
```
User selects "view"
  → TaskManager.get_all_tasks()
  → Return list of tasks
  → UI.display_tasks()
  → Format with status indicators
  → Print to console
```

**Update Task**:
```
User input (ID, new_title, new_description)
  → Validators.validate_id()
  → TaskManager.get_task(id)
  → Exists? ──NO──→ Error
  → YES: Validate new values
  → Update task fields
  → Return confirmation
  → UI displays success
```

**Mark Complete/Incomplete**:
```
User input (ID)
  → Validators.validate_id()
  → TaskManager.get_task(id)
  → Exists? ──NO──→ Error
  → YES: Toggle task.completed
  → Return confirmation
  → UI displays success
```

**Delete Task**:
```
User input (ID)
  → Validators.validate_id()
  → TaskManager.get_task(id)
  → Exists? ──NO──→ Error
  → YES: Remove from storage
  → Return confirmation
  → UI displays success
```

### Memory Management

**Storage Structure**:
```python
class TaskManager:
    def __init__(self):
        self._tasks: dict[int, Task] = {}  # ID -> Task mapping
        self._next_id: int = 1              # Auto-increment counter
```

**Rationale for dict over list**:
- O(1) lookup by ID (vs O(n) for list)
- Direct access: `self._tasks[task_id]`
- Easy deletion without reindexing
- ID gaps after deletion are acceptable (maintain audit trail)

### Error Handling Strategy

**Input Validation**:
- Validate all user inputs before processing
- Provide clear, specific error messages
- Re-prompt after errors (don't crash)

**Error Message Standards**:
- Title empty: "Title cannot be empty"
- Title too long: "Title too long (max 200 characters)"
- Description too long: "Description too long (max 1000 characters)"
- Invalid ID: "Invalid ID. Please enter a valid task number."
- Task not found: "Task with ID {id} does not exist."
- Invalid menu: "Invalid choice. Please select a valid option."

**Exception Handling**:
- Catch unexpected errors with generic handler
- Display user-friendly message
- Log error details to console (since no file logging allowed)
- Continue running (don't crash)

---

## Performance Considerations

**Targets** (from spec SC-005, NFR-006):
- Support at least 100 tasks
- All operations complete within 3 seconds
- No performance degradation with < 1000 tasks

**Design Implications**:
- Dict-based storage: O(1) lookups ensure fast access even with 1000+ tasks
- No expensive operations: No sorting, filtering, or complex queries in Phase I
- Simple linear display: O(n) iteration for "view all" is acceptable for 1000 tasks

**Memory Footprint**:
- Task object: ~200 bytes (id, title, description, completed)
- 1000 tasks: ~200 KB (negligible)
- No memory concerns for target scale

---

## Security Considerations

**In Scope**:
- Input validation (length limits, type checking)
- Prevent empty/malicious inputs from breaking app

**Out of Scope** (Phase I):
- Authentication/authorization (single-user app)
- SQL injection (no database)
- XSS/code injection (no web interface)
- File system access (no persistent storage)

---

## Future Extensibility Notes

**Phase II Considerations** (out of scope for Phase I, but architecture supports):
- Persistent storage: Add `storage.py` module with file/DB adapters
- Task priorities/categories: Extend Task dataclass with new fields
- Search/filter: Add methods to TaskManager
- Undo/redo: Implement command pattern in manager
- Multi-user: Add authentication layer

**Architecture Benefits for Future**:
- Separation of concerns makes it easy to swap UI (e.g., web/GUI)
- TaskManager abstracts storage (can add persistence without changing interface)
- Validators module can be extended with new rules
- Models can be enhanced with new fields without breaking existing code
