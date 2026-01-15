# Tasks: Todo In-Memory Python CLI Application

**Feature**: Todo In-Memory Python CLI Application  
**Branch**: 001-todo-app-cli  
**Spec**: [spec.md](spec.md)  
**Plan**: [plan.md](plan.md)  
**Input**: Feature specification with user stories and CLI contracts

## Summary

Implementation of a Python 3.13+ command-line Todo application with in-memory storage following the Spec-Kit Plus workflow. The application provides CLI commands for adding, listing, updating, deleting, and marking tasks as complete/incomplete.

## Dependencies

- Python 3.13+
- Standard library only (no external dependencies)

## Implementation Strategy

The implementation follows a phased approach with clear separation of concerns:
- Phase 1: Project setup and foundational components command loop in src/main.py
- Phase 2: User Story 1 (Add tasks) - command with title and optical description in src/main.py
- Phase 3: User Story 2 (list tasks) - command with display all task in src/main.py 
- Phase 4: User Story 3 (Mark tasks complete/incomplete) - Essential feature in src/main.py
- Phase 5: User Story 4 (Update task details) - Enhancement in src/main.py
- Phase 6: User Story 5 (Delete tasks) - Complete CRUD in src/main.py
- Phase 7: Polish and cross-cutting concerns

Each user story is independently testable and builds upon the previous functionality.

## Phase 1: Setup

### Goal
Initialize the project structure and create foundational components needed by all user stories.

### Independent Test Criteria
- Project structure matches plan.md
- Core modules can be imported without errors
- Basic application runs without crashing

### Tasks

- [X] T001 Create project structure per implementation plan in src/main.py
- [X] T002 Create src/__init__.py files for proper Python package structure
- [X] T003 Create src/todo_app.py as main application entry point with basic REPL loop
- [X] T004 [P] Create src/models/__init__.py
- [X] T005 [P] Create src/services/__init__.py
- [X] T006 [P] Create src/cli/__init__.py
- [X] T007 [P] Create tests/unit/__init__.py
- [X] T008 [P] Create tests/integration/__init__.py
- [X] T009 [P] Create tests/contract/__init__.py

## Phase 2: Foundational Components

### Goal
Implement the core data model and service layer that will support all user stories.

### Independent Test Criteria
- Task model can be created with required fields
- TaskList can store, retrieve, update, and delete tasks
- TaskService provides business logic for all operations

### Tasks

- [X] T010 [P] Create Task model in src/models/task.py with id, title, description, completed fields
- [X] T011 [P] Implement Task validation rules from data-model.md in src/models/task.py
- [X] T012 [P] Create TaskList collection in src/models/task.py with in-memory storage
- [X] T013 [P] Implement TaskList operations (add, get, update, delete) per data-model.md
- [X] T014 [P] Create TaskService in src/services/task_service.py
- [X] T015 [P] Implement TaskService methods for all required operations
- [X] T016 [P] [US1] Create CLI handler in src/cli/cli_handler.py
- [X] T017 [P] [US1] Implement basic command routing in CLI handler
- [X] T018 [P] [US1] Implement error handling in CLI handler

## Phase 3: User Story 1 - Add New Tasks (Priority: P1)

### Goal
Enable users to add new tasks to their todo list with a title and description.

### Independent Test Criteria
- Can run the application and add a new task
- Added task appears in the task list with a unique ID and completion status
- Title is required and has proper validation
- Description is optional

### Tasks

- [X] T019 [US1] Implement add command in CLI handler per CLI contract
- [X] T020 [US1] Validate title requirements (1-255 chars) in Task model
- [X] T021 [US1] Validate description requirements (0-1000 chars) in Task model
- [X] T022 [US1] Generate unique IDs automatically per data model
- [X] T023 [US1] Set initial completion status to incomplete
- [X] T024 [US1] Return success message with task ID
- [X] T025 [US1] Handle validation errors with appropriate error messages
- [X] T026 [US1] [P] Create unit tests for Task creation in tests/unit/test_task.py
- [X] T027 [US1] [P] Create integration tests for add functionality in tests/integration/test_task_service.py
- [X] T028 [US1] [P] Create contract tests for add command in tests/contract/test_cli_contract.py

## Phase 4: User Story 2 - View Task List (Priority: P1)

### Goal
Enable users to view their complete list of tasks with their unique IDs and completion status.

### Independent Test Criteria
- Can add tasks and then view the complete list
- All tasks are displayed with their IDs and completion status
- Shows appropriate message when no tasks exist

### Tasks

- [X] T029 [US2] Implement list command in CLI handler per CLI contract
- [X] T030 [US2] Retrieve all tasks from TaskList
- [X] T031 [US2] Format output as table with ID, Title, Description, Status
- [X] T032 [US2] Handle empty task list with appropriate message
- [X] T033 [US2] [P] Create unit tests for list functionality in tests/unit/test_task.py
- [X] T034 [US2] [P] Create integration tests for list functionality in tests/integration/test_task_service.py
- [X] T035 [US2] [P] Create contract tests for list command in tests/contract/test_cli_contract.py

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

### Goal
Enable users to mark tasks as complete or incomplete to track progress.

### Independent Test Criteria
- Can add a task, mark it as complete, then view the task list to confirm the status has changed
- Can mark a completed task as incomplete

### Tasks

- [X] T036 [US3] Implement complete command in CLI handler per CLI contract
- [X] T037 [US3] Implement status validation (true/false, complete/incomplete)
- [X] T038 [US3] Update task completion status in Task model
- [X] T039 [US3] Handle invalid task IDs with appropriate error message
- [X] T040 [US3] [P] Create unit tests for status update in tests/unit/test_task.py
- [X] T041 [US3] [P] Create integration tests for complete functionality in tests/integration/test_task_service.py
- [X] T042 [US3] [P] Create contract tests for complete command in tests/contract/test_cli_contract.py

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

### Goal
Enable users to update the details of existing tasks to modify titles or descriptions.

### Independent Test Criteria
- Can add a task, update its details, then view the task to confirm the changes were applied

### Tasks

- [X] T043 [US4] Implement update command in CLI handler per CLI contract
- [X] T044 [US4] Validate updated title and description per data model
- [X] T045 [US4] Update task details in Task model
- [X] T046 [US4] Handle invalid task IDs with appropriate error message
- [X] T047 [US4] [P] Create unit tests for update functionality in tests/unit/test_task.py
- [X] T048 [US4] [P] Create integration tests for update functionality in tests/integration/test_task_service.py
- [X] T049 [US4] [P] Create contract tests for update command in tests/contract/test_cli_contract.py

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

### Goal
Enable users to delete tasks from their list to remove irrelevant items.

### Independent Test Criteria
- Can add a task, delete it, then view the task list to confirm it's no longer present

### Tasks

- [X] T050 [US5] Implement delete command in CLI handler per CLI contract
- [X] T051 [US5] Remove task from TaskList
- [X] T052 [US5] Handle invalid task IDs with appropriate error message
- [X] T053 [US5] [P] Create unit tests for delete functionality in tests/unit/test_task.py
- [X] T054 [US5] [P] Create integration tests for delete functionality in tests/integration/test_task_service.py
- [X] T055 [US5] [P] Create contract tests for delete command in tests/contract/test_cli_contract.py

## Phase 8: Polish & Cross-Cutting Concerns

### Goal
Complete the application with help, exit commands, error handling, and documentation.

### Independent Test Criteria
- All commands work as specified in the CLI contract
- Help command provides useful information
- Application exits gracefully
- Error handling works for all edge cases

### Tasks

- [X] T056 Implement help command per CLI contract
- [X] T057 Implement exit command per CLI contract
- [X] T058 Handle common error cases per CLI contract
- [X] T059 Format input/output per CLI contract specifications
- [X] T060 Validate all commands per validation rules in CLI contract
- [X] T061 Create README.md with setup and usage instructions
- [X] T062 Run full integration test of all features
- [X] T063 Verify no persistent storage is used
- [X] T064 Verify all constitutional requirements are met
- [X] T065 Final validation against feature specification

## Parallel Execution Examples

### Example 1: Task Creation and Validation
- T010, T011 can run in parallel (Task model and validation)
- T019, T020, T021, T022, T023, T024, T025 can run in parallel with T026, T027, T028 (implementation and testing)

### Example 2: User Story 2 Implementation
- T029, T030, T031, T032 can run in parallel with T033, T034, T035 (implementation and testing)

### Example 3: Multiple User Stories
- Once foundational components are complete (T010-T018), all user stories can be implemented in parallel
- US2, US3, US4, US5 can be worked on simultaneously after US1 completion