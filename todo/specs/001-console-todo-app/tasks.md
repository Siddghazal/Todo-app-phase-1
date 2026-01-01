# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/todo_app/
- [x] T002 Initialize Python project with proper directory structure (models/, services/, cli/)
- [x] T003 [P] Create __init__.py files in all directories (src/todo_app/, src/todo_app/models/, src/todo_app/services/, src/todo_app/cli/)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task data model in src/todo_app/models/task.py
- [x] T005 Create TaskService in src/todo_app/services/task_service.py
- [x] T006 Create in-memory storage mechanism for tasks
- [x] T007 Implement ID generation strategy for tasks
- [x] T008 Create custom exceptions for error handling in src/todo_app/exceptions.py
- [x] T009 Implement input validation functions

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks to their todo list

**Independent Test**: The application allows users to add new tasks to an initially empty list and displays a confirmation that the task was added successfully.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for Task creation in tests/unit/test_task.py
- [x] T011 [P] [US1] Unit test for TaskService.add_task() in tests/unit/test_task_service.py

### Implementation for User Story 1

- [x] T012 [P] [US1] Implement Task class with id, description, status attributes in src/todo_app/models/task.py
- [x] T013 [US1] Implement TaskService.add_task() method in src/todo_app/services/task_service.py
- [x] T014 [US1] Implement input validation for task description in src/todo_app/services/task_service.py
- [x] T015 [US1] Add CLI menu option for adding tasks in src/todo_app/cli/main.py
- [x] T016 [US1] Implement user input handling for task description in src/todo_app/cli/main.py
- [x] T017 [US1] Add success confirmation message when task is added in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Enable users to view their complete task list

**Independent Test**: The application displays all tasks in the list with their ID, description, and completion status.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T018 [P] [US2] Unit test for TaskService.get_all_tasks() in tests/unit/test_task_service.py
- [x] T019 [P] [US2] Unit test for displaying tasks in tests/unit/test_cli.py

### Implementation for User Story 2

- [x] T020 [P] [US2] Implement TaskService.get_all_tasks() method in src/todo_app/services/task_service.py
- [x] T021 [US2] Implement TaskService.get_task_display_format() method in src/todo_app/services/task_service.py
- [x] T022 [US2] Add CLI menu option for viewing tasks in src/todo_app/cli/main.py
- [x] T023 [US2] Implement task list display formatting in src/todo_app/cli/main.py
- [x] T024 [US2] Handle empty task list case with appropriate message in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 5 - Mark Task Complete / Incomplete (Priority: P1)

**Goal**: Enable users to mark tasks as complete or incomplete

**Independent Test**: The application allows users to toggle the completion status of tasks by providing their ID.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T025 [P] [US5] Unit test for TaskService.mark_task_complete() in tests/unit/test_task_service.py
- [x] T026 [P] [US5] Unit test for TaskService.mark_task_incomplete() in tests/unit/test_task_service.py

### Implementation for User Story 5

- [x] T027 [P] [US5] Implement TaskService.mark_task_complete() method in src/todo_app/services/task_service.py
- [x] T028 [P] [US5] Implement TaskService.mark_task_incomplete() method in src/todo_app/services/task_service.py
- [x] T029 [US5] Add CLI menu option for marking tasks complete in src/todo_app/cli/main.py
- [x] T030 [US5] Add CLI menu option for marking tasks incomplete in src/todo_app/cli/main.py
- [x] T031 [US5] Implement user input handling for task ID in src/todo_app/cli/main.py
- [x] T032 [US5] Implement validation for task ID when marking complete/incomplete in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2 AND 5 should all work independently

---

## Phase 6: User Story 3 - Update Task (Priority: P2)

**Goal**: Enable users to update the description of existing tasks

**Independent Test**: The application allows users to modify the description of an existing task by providing its ID.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T033 [P] [US3] Unit test for TaskService.update_task() in tests/unit/test_task_service.py

### Implementation for User Story 3

- [x] T034 [P] [US3] Implement TaskService.update_task() method in src/todo_app/services/task_service.py
- [x] T035 [US3] Add CLI menu option for updating tasks in src/todo_app/cli/main.py
- [x] T036 [US3] Implement user input handling for task ID and new description in src/todo_app/cli/main.py
- [x] T037 [US3] Implement validation for task ID and new description in src/todo_app/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2, 5 AND 3 should all work independently

---

## Phase 7: User Story 4 - Delete Task (Priority: P2)

**Goal**: Enable users to delete tasks from their list

**Independent Test**: The application allows users to remove a task from the list by providing its ID.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T038 [P] [US4] Unit test for TaskService.delete_task() in tests/unit/test_task_service.py

### Implementation for User Story 4

- [x] T039 [P] [US4] Implement TaskService.delete_task() method in src/todo_app/services/task_service.py
- [x] T040 [US4] Add CLI menu option for deleting tasks in src/todo_app/cli/main.py
- [x] T041 [US4] Implement user input handling for task ID in src/todo_app/cli/main.py
- [x] T042 [US4] Implement validation for task ID when deleting in src/todo_app/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T043 [P] Implement comprehensive error handling for all operations in src/todo_app/cli/main.py
- [x] T044 [P] Add input validation for all user inputs across all features
- [x] T045 [P] Implement consistent error messages for invalid IDs and empty lists
- [x] T046 [P] Add integration tests for CLI functionality in tests/integration/test_cli.py
- [x] T047 [P] Add documentation comments to all methods and classes
- [x] T048 [P] Implement main application loop in src/todo_app/cli/main.py
- [x] T049 [P] Add graceful exit functionality to the application
- [x] T050 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 5 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US5 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US5/US3 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints/cli
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task creation in tests/unit/test_task.py"
Task: "Unit test for TaskService.add_task() in tests/unit/test_task_service.py"

# Launch all models for User Story 1 together:
Task: "Implement Task class with id, description, status attributes in src/todo_app/models/task.py"
```

---

## Implementation Strategy

### MVP First (User Stories 1, 2, 5 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Task)
4. Complete Phase 4: User Story 2 (View Task List)
5. Complete Phase 5: User Story 5 (Mark Task Complete/Incomplete)
6. **STOP and VALIDATE**: Test User Stories 1, 2, and 5 independently
7. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 5 → Test independently → Deploy/Demo
5. Add User Story 3 → Test independently → Deploy/Demo
6. Add User Story 4 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 5
   - Developer D: User Story 3
   - Developer E: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence