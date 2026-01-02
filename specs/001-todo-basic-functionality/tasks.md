---
description: "Task list for todo in-memory Python console app implementation"
---

# Tasks: Todo In-Memory Python Console App - Basic Functionality

**Input**: Design documents from `/specs/001-todo-basic-functionality/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: No automated tests in Phase I per constitution. Manual validation only.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

All source code under `src/todo_app/` per plan.md structure.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic Python package structure

- [X] T001 Create src/todo_app/ directory structure
- [X] T002 Create empty src/todo_app/__init__.py file

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data and validation infrastructure that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T003 [P] Create Task dataclass in src/todo_app/models.py with id, title, description, completed fields and validation in __post_init__
- [X] T004 [P] Create validate_title function in src/todo_app/validators.py (strip whitespace, check empty, check max 200 chars)
- [X] T005 [P] Create validate_description function in src/todo_app/validators.py (check max 1000 chars)
- [X] T006 [P] Create validate_task_id function in src/todo_app/validators.py (check numeric, positive integer)

**Checkpoint**: Foundation ready - Task model and validators complete. User story implementation can now begin in parallel.

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and description, then view all tasks in a list. This is the absolute minimum viable product.

**Independent Test**: Launch app, add 2-3 tasks with different titles and descriptions, display the task list, verify all tasks appear with IDs, titles, descriptions, and completion status (incomplete by default).

### Implementation for User Story 1

- [X] T007 [US1] Create TaskManager class in src/todo_app/manager.py with __init__ (initialize _tasks dict and _next_id counter)
- [X] T008 [US1] Implement TaskManager.add_task(title, description) method in src/todo_app/manager.py (validate, create Task, assign ID, store, increment counter, return Task)
- [X] T009 [US1] Implement TaskManager.get_all_tasks() method in src/todo_app/manager.py (return list of all tasks)
- [X] T010 [US1] Create display_menu function in src/todo_app/ui.py (print numbered menu with all 7 options)
- [X] T011 [US1] Create get_menu_choice function in src/todo_app/ui.py (get input, validate 1-7, re-prompt on error)
- [X] T012 [US1] Create get_task_input function in src/todo_app/ui.py (prompt for title and description, validate using validators, re-prompt on errors)
- [X] T013 [US1] Create display_tasks function in src/todo_app/ui.py (iterate tasks, format with status indicators, print each with ID/title/description/status, handle empty list)
- [X] T014 [US1] Create display_success and display_error functions in src/todo_app/ui.py (print success/error messages)
- [X] T015 [US1] Create run_app function in src/todo_app/ui.py (main loop: create TaskManager, loop display menu, get choice, handle add/view operations, handle exit)
- [X] T016 [US1] Create src/todo_app/__main__.py entry point (import ui.run_app, call it if __name__ == "__main__")

**Checkpoint**: At this point, User Story 1 should be fully functional. Users can add tasks and view all tasks. Test by running `python -m src.todo_app`.

**Manual Test Checklist for US1**:
- [ ] Add task with title "Buy groceries" and description "Milk, eggs, bread" → task created with ID 1, confirmation displayed
- [ ] Add 2 more tasks → tasks created with IDs 2 and 3
- [ ] View all tasks → all 3 tasks displayed with IDs, titles, descriptions, and status (all incomplete)
- [ ] View tasks when list is empty (delete test data and restart) → "No tasks exist" message displayed
- [ ] Add task with title only (empty description) → task created with empty description
- [ ] Try to add task with empty title → error "Title cannot be empty", re-prompted
- [ ] Try to add task with 201-char title → error "Title too long (max 200 characters)", re-prompted
- [ ] Try to add task with 1001-char description → error "Description too long (max 1000 characters)", re-prompted

---

## Phase 4: User Story 2 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete to track progress.

**Independent Test**: Add 2 tasks, mark one as complete, view list to verify status indicators differ, mark it incomplete again to verify toggle behavior.

### Implementation for User Story 2

- [X] T017 [P] [US2] Implement TaskManager.get_task(task_id) method in src/todo_app/manager.py (lookup task by ID, return Task or None)
- [X] T018 [P] [US2] Implement TaskManager.mark_complete(task_id) method in src/todo_app/manager.py (get task, check exists, set completed=True, return Task)
- [X] T019 [P] [US2] Implement TaskManager.mark_incomplete(task_id) method in src/todo_app/manager.py (get task, check exists, set completed=False, return Task)
- [X] T020 [US2] Create get_task_id function in src/todo_app/ui.py (prompt for task ID, validate using validators.validate_task_id, re-prompt on error)
- [X] T021 [US2] Add mark complete/incomplete handlers to run_app function in src/todo_app/ui.py (menu options 4 and 5: get ID, call manager methods, catch errors, display success/error)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Test marking tasks complete and incomplete.

**Manual Test Checklist for US2**:
- [ ] Add 2 tasks, mark task ID 1 complete → task status changes to complete, confirmation displayed
- [ ] View all tasks → task ID 1 shows as complete (e.g., "[✓]"), task ID 2 shows as incomplete (e.g., "[ ]")
- [ ] Mark task ID 1 incomplete → task status changes to incomplete, confirmation displayed
- [ ] Try to mark non-existent task ID 99 complete → error "Task with ID 99 does not exist."
- [ ] Try to mark with invalid ID "abc" → error "Invalid ID. Please enter a valid task number.", re-prompted
- [ ] Try to mark with invalid ID "0" → error "Invalid ID. Please enter a valid task number.", re-prompted

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Enable users to update the title and/or description of existing tasks.

**Independent Test**: Add a task, update its title, verify the change, then update its description, confirm both updates persist in the task list view.

### Implementation for User Story 3

- [X] T022 [US3] Implement TaskManager.update_task(task_id, title, description) method in src/todo_app/manager.py (get task, check exists, validate new title/description if provided, update fields, return Task)
- [X] T023 [US3] Create get_update_input function in src/todo_app/ui.py (prompt for task ID, then new title and description, validate all inputs, allow skipping title/description, re-prompt on errors)
- [X] T024 [US3] Add update task handler to run_app function in src/todo_app/ui.py (menu option 3: get update input, call manager.update_task, catch errors, display success/error)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Test updating task titles and descriptions.

**Manual Test Checklist for US3**:
- [ ] Add task with title "Buy stuff" and description "Things", update title to "Buy groceries" → title updated, confirmation displayed
- [ ] View task → title is "Buy groceries", description is still "Things"
- [ ] Update only description to "Milk, eggs, bread" → description updated, title unchanged
- [ ] Update both title and description in one operation → both fields updated successfully
- [ ] Try to update non-existent task ID 99 → error "Task with ID 99 does not exist."
- [ ] Try to update with empty title → error "Title cannot be empty", re-prompted
- [ ] Try to update with 201-char title → error "Title too long (max 200 characters)", re-prompted
- [ ] Try to update with 1001-char description → error "Description too long (max 1000 characters)", re-prompted

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Enable users to delete tasks by ID to remove unwanted items.

**Independent Test**: Add 3 tasks, delete one by ID, view list to confirm it's gone, verify count decreased, attempt to delete same ID again to confirm proper error handling.

### Implementation for User Story 4

- [X] T025 [US4] Implement TaskManager.delete_task(task_id) method in src/todo_app/manager.py (check if task exists, delete from _tasks dict, return True/False)
- [X] T026 [US4] Add delete task handler to run_app function in src/todo_app/ui.py (menu option 6: get task ID, call manager.delete_task, display success if True or error if False)

**Checkpoint**: At this point, User Stories 1-4 should all work independently. Test deleting tasks.

**Manual Test Checklist for US4**:
- [ ] Add 3 tasks, delete task ID 2 → task removed, confirmation displayed
- [ ] View all tasks → only 2 tasks shown, task ID 2 is not present
- [ ] Try to delete task ID 2 again → error "Task with ID 2 does not exist." or similar
- [ ] Delete last remaining task, then view all tasks → "No tasks exist" message displayed
- [ ] Try to delete with invalid ID "xyz" → error "Invalid ID. Please enter a valid task number.", re-prompted

---

## Phase 7: User Story 5 - Exit Application (Priority: P5)

**Goal**: Provide clear exit functionality to terminate the application gracefully.

**Independent Test**: Launch app, select exit option, verify application terminates gracefully with goodbye message.

### Implementation for User Story 5

- [X] T027 [US5] Add exit handler to run_app function in src/todo_app/ui.py (menu option 7: display goodbye message, break loop to terminate)

**Checkpoint**: All 5 user stories complete. Application is fully functional with all required features.

**Manual Test Checklist for US5**:
- [ ] Select exit option from menu → application displays goodbye message and terminates gracefully
- [ ] Add tasks, then exit → application exits immediately without prompting (data not persisted)

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Documentation, final validation, and polish

- [X] T028 Update README.md with project description, setup instructions (Python 3.13+ required), and run instructions (python -m src.todo_app)
- [X] T029 Verify CLAUDE.md contains accurate Claude Code guidance (should already exist from template)
- [ ] T030 Run comprehensive manual test suite against all acceptance scenarios from spec.md
- [ ] T031 Verify all error messages match specification exactly (FR-012 compliance)
- [ ] T032 Code quality review: check type hints on all functions, PEP 8 compliance, meaningful names, no code duplication
- [ ] T033 Performance test: add 100+ tasks, verify all operations complete within 3 seconds (SC-005, NFR-006)

**Checkpoint**: Application complete, tested, and documented. Ready for final review and delivery.

---

## Dependencies & Execution Strategy

### User Story Dependencies

```
Phase 1 (Setup) → Phase 2 (Foundational) → All User Stories can proceed

User Story Dependencies:
- US1 (Add/View): INDEPENDENT - depends only on foundational
- US2 (Mark Complete/Incomplete): INDEPENDENT - depends only on foundational
- US3 (Update): INDEPENDENT - depends only on foundational
- US4 (Delete): INDEPENDENT - depends only on foundational
- US5 (Exit): INDEPENDENT - depends only on foundational

All user stories are independent and can be implemented in any order after Phase 2.
```

### Parallel Execution Opportunities

**Phase 2 (Foundational)**: Tasks T003-T006 can all run in parallel (marked with [P])
- T003: models.py
- T004: validators.py - validate_title
- T005: validators.py - validate_description
- T006: validators.py - validate_task_id

**Within Each User Story**: Some tasks can run in parallel:
- US1: T010-T014 (UI functions) can be developed in parallel if interfaces are defined
- US2: T017-T019 (TaskManager methods) can run in parallel

**Across User Stories**: After Phase 2, ALL user stories (US1-US5) can be implemented in parallel by different developers/agents since they are independent.

### Recommended Implementation Order

**Minimum Viable Product (MVP)**: Complete through Phase 3 (User Story 1 only)
- Delivers: Add tasks and view tasks
- Testing: Can validate core functionality works
- Value: Users can track tasks (read and write)

**Incremental Delivery**:
1. **MVP**: US1 (Add/View) - Core functionality
2. **Iteration 2**: US2 (Mark Complete) - State management
3. **Iteration 3**: US3 (Update) - Edit capability
4. **Iteration 4**: US4 (Delete) - Full CRUD
5. **Iteration 5**: US5 (Exit) + Polish - Production ready

**Alternatively** (if parallel development available):
1. Complete Phase 1 + Phase 2 (foundational)
2. Implement US1, US2, US3, US4, US5 in parallel
3. Integration and polish

---

## Task Summary

**Total Tasks**: 33 tasks
- Phase 1 (Setup): 2 tasks
- Phase 2 (Foundational): 4 tasks
- Phase 3 (US1 - Add/View): 10 tasks
- Phase 4 (US2 - Mark Complete/Incomplete): 5 tasks
- Phase 5 (US3 - Update): 3 tasks
- Phase 6 (US4 - Delete): 2 tasks
- Phase 7 (US5 - Exit): 1 task
- Phase 8 (Polish): 6 tasks

**Parallel Opportunities**:
- 4 tasks in Phase 2 (foundational)
- Multiple tasks within US1 (UI functions)
- All 5 user stories can be developed in parallel after Phase 2

**Independent Test Criteria**:
- Each user story phase includes manual test checklist
- Each user story can be tested independently
- No cross-story dependencies

**MVP Scope**: Phase 1 + Phase 2 + Phase 3 (Tasks T001-T016) = 16 tasks for minimum viable product

---

## Format Validation

✅ All tasks follow required format: `- [ ] [ID] [P?] [Story?] Description`
✅ All task IDs sequential (T001-T033)
✅ All user story tasks labeled ([US1], [US2], etc.)
✅ Parallel tasks marked with [P]
✅ All implementation tasks include file paths
✅ Setup and foundational tasks have no story labels
✅ Polish tasks have no story labels

---

## Next Steps

1. **Begin Implementation**: Start with Phase 1 (Setup) and Phase 2 (Foundational)
2. **MVP First**: Implement Phase 3 (User Story 1) to get working application
3. **Incremental Delivery**: Add User Stories 2-5 in priority order
4. **Test Continuously**: Use manual test checklists after each phase
5. **Polish Last**: Complete Phase 8 after all user stories work

Run `/sp.implement` or work through tasks manually via Claude Code.
