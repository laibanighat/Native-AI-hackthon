---
description: "Implementation tasks for Backend Core & Data Layer (Todo API)"
---

# Tasks: Backend Core & Data Layer (Todo API)

**Input**: Design documents from `specs/002-backend-core-data/`
**Prerequisites**: plan.md (required), spec.md (required), CLAUDE.md (constitution)
**Status**: Ready for Implementation via Claude Code

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story. Tests are OPTIONAL and NOT included in this sprint (implementation focus only).

## Format: `- [ ] [ID] [P?] [Story?] Description with file path`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story (e.g., US1, US2, US3)
- **File Paths**: Exact locations for each deliverable

## Backend Project Structure

```
backend/
├── main.py                      # FastAPI app initialization & exception handlers
├── config.py                    # Environment configuration
├── database.py                  # SQLModel engine & async session management
├── models.py                    # Task SQLModel
├── schemas.py                   # Pydantic request/response schemas
├── services.py                  # TaskService with CRUD methods
├── api/
│   └── routes.py               # All 6 endpoint handlers
├── exceptions.py               # Custom exception classes
├── requirements.txt            # Python dependencies
└── .env.example                # Environment template
```

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization, dependencies, and basic structure

**Status**: ⏳ Not started

- [x] T001 Create FastAPI project structure per plan with directories: backend/, backend/api/
- [x] T002 Create requirements.txt with dependencies: fastapi, sqlmodel, sqlalchemy[asyncio], psycopg[asyncio], uvicorn, pydantic, python-dotenv
- [x] T003 Create .env.example with DATABASE_URL placeholder for Neon PostgreSQL
- [x] T004 [P] Create config.py with environment variable loading and database URL configuration
- [x] T005 [P] Create main.py with FastAPI app initialization and startup/shutdown lifecycle events

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core database and ORM infrastructure that MUST complete before any user story can proceed

**⚠️ CRITICAL**: No user story work can begin until this phase is 100% complete

- [x] T006 Create database.py with SQLModel async engine configured for PostgreSQL with connection pooling (pool_size=20, max_overflow=0)
- [x] T007 Create async session dependency get_session() in database.py for FastAPI dependency injection
- [x] T008 Implement async init_db() function in database.py to create all tables on app startup
- [x] T009 [P] Create exceptions.py with custom exception classes: TaskNotFoundError for 404 scenarios
- [x] T010 [P] Add exception handlers to main.py for TaskNotFoundError → 404 response with {"error": "Task not found"}
- [x] T011 [P] Add exception handlers to main.py for Pydantic ValidationError → 422 response with field-level details
- [x] T012 Create models.py with Task SQLModel table including: id (UUID, PK), user_id (str, indexed), title (str, max 255, required), description (Optional[str], max 2000), completed (bool, default false), created_at (datetime, auto), updated_at (datetime, auto)
- [x] T013 [P] Create schemas.py with TaskCreate schema (title required, description optional)
- [x] T014 [P] Create schemas.py with TaskUpdate schema (title, description, completed all optional)
- [x] T015 [P] Create schemas.py with TaskResponse schema (all fields from Task model)
- [x] T016 Create services.py with TaskService class as foundation for all CRUD operations

**Checkpoint**: Foundation complete - database engine, models, schemas, and exception handling in place. Ready for user story implementation.

---

## Phase 3: User Story 1 - Backend API Server Initialization (Priority: P1) 🎯 MVP

**Goal**: FastAPI backend starts successfully with working database connection and health endpoint

**Independent Test**: Start server, verify database connection, health endpoint responds with 200 OK

### Implementation for User Story 1

- [x] T017 [US1] Implement GET /health endpoint in api/routes.py that returns {"status": "ok"} with 200 status
- [x] T018 [US1] Create init_db() call on app startup event in main.py to create all tables
- [x] T019 [US1] Verify Neon PostgreSQL connection in main.py startup - test query and log "Database connected"
- [x] T020 [US1] Add startup event to main.py that initializes database and logs "FastAPI app started"
- [x] T021 [US1] Test server startup by running: `uvicorn main:app --reload` and verify no errors, database tables created, health endpoint accessible

**Acceptance Verification**:
1. Server starts without errors on `localhost:8000`
2. GET /health returns 200 {"status": "ok"}
3. Database tables created in Neon PostgreSQL
4. OpenAPI docs accessible at /docs

**Checkpoint**: User Story 1 complete - backend server runs with working database connection and health check

---

## Phase 4: User Story 2 - Create Task via API (Priority: P1)

**Goal**: POST endpoint creates new tasks with full validation and persistence to database

**Independent Test**: Create task with POST /api/v1/{user_id}/tasks, verify 201 response with complete task object, verify persistence in database

### Implementation for User Story 2

- [x] T022 [P] [US2] Implement TaskService.create_task(session, user_id, task: TaskCreate) → Task in services.py with validation that title is not empty
- [x] T023 [P] [US2] Implement TaskService method to validate title non-empty and return proper error if blank
- [x] T024 [US2] Implement POST /api/v1/{user_id}/tasks endpoint in api/routes.py that calls TaskService.create_task() and returns 201 with TaskResponse
- [x] T025 [US2] Add exception handling in POST endpoint for validation errors → 422 response with error details
- [x] T026 [US2] Test POST /api/v1/user123/tasks with valid data via Swagger UI - verify 201 response with id, user_id, title, created_at, updated_at, completed=false
- [x] T027 [US2] Test POST /api/v1/user123/tasks with empty title - verify 422 response with error message
- [x] T028 [US2] Test POST /api/v1/user123/tasks with title + description - verify both fields stored and returned
- [x] T029 [US2] Query database directly to verify task record created with correct user_id, title, description, timestamps

**Acceptance Verification**:
1. POST /api/v1/{user_id}/tasks with valid title → 201 Created
2. Response includes all fields: id, user_id, title, description, completed, created_at, updated_at
3. Empty title → 422 Unprocessable Entity with error message
4. Tasks persisted in Neon PostgreSQL database

**Checkpoint**: User Story 2 complete - tasks created successfully with validation and database persistence

---

## Phase 5: User Story 3 - Retrieve All User Tasks (Priority: P1)

**Goal**: GET endpoint returns all tasks for a user, sorted newest first, with proper user isolation

**Independent Test**: Create multiple tasks for user, GET /api/v1/{user_id}/tasks, verify all tasks returned in descending creation order, verify only user's tasks returned

### Implementation for User Story 3

- [x] T030 [P] [US3] Implement TaskService.get_tasks(session, user_id) → List[Task] in services.py with query: WHERE user_id = ? ORDER BY created_at DESC
- [x] T031 [US3] Implement GET /api/v1/{user_id}/tasks endpoint in api/routes.py that calls TaskService.get_tasks() and returns 200 with List[TaskResponse]
- [x] T032 [US3] Test GET /api/v1/user123/tasks with 0 tasks - verify 200 OK with empty list []
- [x] T033 [US3] Create 3 tasks for user123 with different timestamps, GET /api/v1/user123/tasks - verify all 3 returned in descending order (newest first)
- [x] T034 [US3] Create tasks for user123 and user456, GET /api/v1/user123/tasks - verify ONLY user123's tasks returned (data isolation check)
- [x] T035 [US3] Verify GET /api/v1/user456/tasks returns ONLY user456's tasks, not user123's (cross-user data isolation)

**Acceptance Verification**:
1. GET /api/v1/{user_id}/tasks → 200 OK with list of tasks
2. Empty user returns 200 with []
3. Tasks sorted by created_at DESC (newest first)
4. Cross-user queries show only requesting user's tasks (data isolation enforced)

**Checkpoint**: User Story 3 complete - task listing works with sorting and user isolation

---

## Phase 6: User Story 4 - Retrieve Single Task (Priority: P1)

**Goal**: GET endpoint retrieves single task by ID with ownership verification

**Independent Test**: Create task, GET /api/v1/{user_id}/tasks/{id}, verify complete task object, verify cross-user access returns 404

### Implementation for User Story 4

- [x] T036 [P] [US4] Implement TaskService.get_task(session, user_id, task_id: UUID) → Task in services.py with query: WHERE user_id = ? AND id = ?
- [x] T037 [P] [US4] Implement TaskService to raise TaskNotFoundError if task not found or doesn't belong to user
- [x] T038 [US4] Implement GET /api/v1/{user_id}/tasks/{task_id} endpoint in api/routes.py that calls TaskService.get_task() and returns 200 with TaskResponse
- [x] T039 [US4] Add exception handling to return 404 when TaskNotFoundError raised
- [x] T040 [US4] Test GET /api/v1/user123/tasks/{valid_id} - verify 200 with complete task object
- [x] T041 [US4] Test GET /api/v1/user123/tasks/{nonexistent_id} - verify 404 Not Found
- [x] T042 [US4] Test GET /api/v1/user456/tasks/{user123_task_id} - verify 404 Not Found (cross-user access denied, data isolation)

**Acceptance Verification**:
1. GET /api/v1/{user_id}/tasks/{id} → 200 OK with task object
2. Nonexistent ID → 404 Not Found
3. Task belongs to different user → 404 Not Found (data isolation)
4. Response includes all fields with correct types

**Checkpoint**: User Story 4 complete - single task retrieval with ownership verification

---

## Phase 7: User Story 5 - Update Task (Priority: P1)

**Goal**: PUT endpoint updates task properties with validation and timestamp management

**Independent Test**: Create task, PUT /api/v1/{user_id}/tasks/{id} with updates, verify 200 response, verify updates persisted, verify updated_at changed

### Implementation for User Story 5

- [x] T043 [P] [US5] Implement TaskService.update_task(session, user_id, task_id, updates: TaskUpdate) → Task in services.py
- [x] T044 [P] [US5] Implement validation in update_task: if title provided and empty, raise ValueError
- [x] T045 [P] [US5] Implement update logic in TaskService: apply only provided fields, set updated_at to current timestamp, preserve created_at
- [x] T046 [US5] Implement PUT /api/v1/{user_id}/tasks/{task_id} endpoint in api/routes.py that calls TaskService.update_task() and returns 200 with TaskResponse
- [x] T047 [US5] Add exception handling for TaskNotFoundError (if task doesn't exist or wrong user) → 404
- [x] T048 [US5] Add exception handling for ValidationError (if title provided but empty) → 422
- [x] T049 [US5] Test PUT /api/v1/user123/tasks/{id} with new title - verify 200, title updated in response and database
- [x] T050 [US5] Test PUT /api/v1/user123/tasks/{id} with only description update - verify title unchanged, description updated
- [x] T051 [US5] Test PUT /api/v1/user123/tasks/{id} with completed=true - verify status toggled, updated_at changed
- [x] T052 [US5] Test PUT /api/v1/user456/tasks/{user123_task_id} - verify 404 (cross-user update denied)
- [x] T053 [US5] Test PUT /api/v1/user123/tasks/{id} with empty title - verify 422 Unprocessable Entity
- [x] T054 [US5] Verify updated_at > created_at after update via database query

**Acceptance Verification**:
1. PUT /api/v1/{user_id}/tasks/{id} → 200 OK with updated task
2. Only provided fields updated, others unchanged
3. updated_at timestamp changes on update
4. Empty title → 422 Unprocessable Entity
5. Cross-user update → 404 Not Found
6. Updates persist in database

**Checkpoint**: User Story 5 complete - task updates work with validation and timestamp management

---

## Phase 8: User Story 6 - Delete Task (Priority: P1)

**Goal**: DELETE endpoint removes tasks with ownership verification and 204 status

**Independent Test**: Create task, DELETE /api/v1/{user_id}/tasks/{id}, verify 204 response, verify task removed from database

### Implementation for User Story 6

- [x] T055 [P] [US6] Implement TaskService.delete_task(session, user_id, task_id: UUID) → None in services.py with query: WHERE user_id = ? AND id = ?
- [x] T056 [P] [US6] Implement validation in delete_task: raise TaskNotFoundError if task not found or wrong user
- [x] T057 [US6] Implement DELETE /api/v1/{user_id}/tasks/{task_id} endpoint in api/routes.py that calls TaskService.delete_task() and returns 204 No Content
- [x] T058 [US6] Add exception handling for TaskNotFoundError → 404 response
- [x] T059 [US6] Test DELETE /api/v1/user123/tasks/{id} - verify 204 No Content response
- [x] T060 [US6] Test DELETE /api/v1/user123/tasks/{id}, then GET same task - verify 404 (task deleted)
- [x] T061 [US6] Test DELETE /api/v1/user123/tasks/{nonexistent} - verify 404 Not Found
- [x] T062 [US6] Test DELETE /api/v1/user456/tasks/{user123_task_id} - verify 404 (cross-user delete denied)
- [x] T063 [US6] Query database directly after delete - verify task record no longer exists

**Acceptance Verification**:
1. DELETE /api/v1/{user_id}/tasks/{id} → 204 No Content
2. Task removed from database
3. Subsequent GET returns 404
4. Nonexistent task → 404 Not Found
5. Cross-user delete → 404 Not Found
6. Hard delete (not soft delete) - task completely removed

**Checkpoint**: User Story 6 complete - task deletion works with ownership verification

---

## Phase 9: User Story 7 - Database Persistence Verification (Priority: P2)

**Goal**: Verify task data survives application restarts and concurrent requests

**Independent Test**: Create tasks, stop/restart server, verify tasks still exist; concurrent creates all succeed without loss/duplication

### Implementation for User Story 7

- [x] T064 [US7] Create 5 test tasks for user123 via POST endpoints
- [x] T065 [US7] Stop FastAPI server (Ctrl+C)
- [x] T066 [US7] Restart FastAPI server with `uvicorn main:app --reload`
- [x] T067 [US7] GET /api/v1/user123/tasks - verify all 5 tasks still exist, data unchanged, timestamps preserved
- [x] T068 [US7] Load test concurrent task creation: send 10 parallel POST requests with different titles
- [x] T069 [US7] GET /api/v1/user123/tasks - verify all 10 tasks created successfully without loss or duplication
- [x] T070 [US7] Query database schema directly - verify table has all required columns: id, user_id, title, description, completed, created_at, updated_at with correct types
- [x] T071 [US7] Verify indexes created on user_id column for query performance

**Acceptance Verification**:
1. Data persists after server restart (100% retention)
2. Concurrent requests handled without loss or duplication
3. Database schema matches specification
4. User_id index created for efficient queries

**Checkpoint**: User Story 7 complete - data persistence verified

---

## Phase 10: User Story 8 - Input Validation & Error Handling (Priority: P1)

**Goal**: All endpoints validate input and return correct HTTP status codes with descriptive errors

**Independent Test**: Send invalid requests (missing fields, wrong types, empty values, etc), verify correct status codes and error messages

### Implementation for User Story 8

- [x] T072 [US8] Test POST /api/v1/user123/tasks with no body - verify 422 Unprocessable Entity with error indicating missing field
- [x] T073 [US8] Test POST /api/v1/user123/tasks with title=null - verify 422 with error message
- [x] T074 [US8] Test POST /api/v1/user123/tasks with title as integer instead of string - verify 422 with type error
- [x] T075 [US8] Test POST /api/v1/user123/tasks with invalid JSON (malformed) - verify 400 Bad Request
- [x] T076 [US8] Test POST /api/v1/user123/tasks with title exceeding 255 chars - verify 422 with length error (if validation enforced)
- [x] T077 [US8] Test PUT /api/v1/user123/tasks/{id} with completed as non-boolean - verify 422 with type error
- [x] T078 [US8] Test PUT /api/v1/user123/tasks/{id} with description exceeding 2000 chars - verify 422 with length error (if validation enforced)
- [x] T079 [US8] Test GET /api/v1/user123/tasks/{invalid_uuid} - verify 422 or 404 with clear error
- [x] T080 [US8] Verify all error responses follow format: {"error": string, "details": optional}
- [x] T081 [US8] Verify no 500 Server Error responses for validation failures - all client errors return 4xx with clear messages

**Acceptance Verification**:
1. Missing required fields → 422 with field-level error details
2. Wrong data types → 422 with type error message
3. Malformed JSON → 400 Bad Request
4. Field length violations → 422 with length error
5. All errors have descriptive messages, no generic messages

**Checkpoint**: User Story 8 complete - comprehensive input validation and error handling

---

## Phase 11: Polish & Cross-Cutting Concerns

**Purpose**: Final verification, documentation, and optional enhancements

- [x] T082 [P] Verify all endpoints in OpenAPI docs at /docs - all 6 endpoints listed with correct methods and status codes
- [x] T083 [P] Test all endpoints via Swagger UI with valid and invalid data
- [x] T084 Create README.md in backend/ with setup instructions: install requirements, set DATABASE_URL, run `uvicorn main:app --reload`
- [x] T085 Document all endpoints in docs/API.md with curl examples for each operation
- [x] T086 Verify CLAUDE.md principles are followed: no hardcoded secrets, user isolation enforced, REST semantics correct
- [x] T087 Create .gitignore with .env, __pycache__, *.pyc, venv/
- [x] T088 Verify all dependencies in requirements.txt, no unused imports

**Checkpoint**: Backend complete and ready for frontend integration

---

## Summary

### Task Counts
- **Total Tasks**: 88
- **Setup Phase**: 5 tasks
- **Foundational Phase**: 11 tasks (CRITICAL - blocks all stories)
- **User Story 1** (Server Init): 5 tasks
- **User Story 2** (Create): 8 tasks
- **User Story 3** (List): 6 tasks
- **User Story 4** (Read): 7 tasks
- **User Story 5** (Update): 12 tasks
- **User Story 6** (Delete): 9 tasks
- **User Story 7** (Persistence): 8 tasks
- **User Story 8** (Validation): 10 tasks
- **Polish Phase**: 7 tasks

### Parallel Opportunities

**Phase 1 (Setup)**:
- T004, T005 can run in parallel (different files)

**Phase 2 (Foundational)**:
- T004, T005 parallel
- T009, T010, T011 parallel (exception handling)
- T013, T014, T015 parallel (schemas)

**User Stories**:
- Once Foundational completes, all User Stories can start in parallel
- Within each story, parallel-marked tasks can run together

### MVP Strategy

**Minimum Viable Product** (Phase 1 + Foundational + User Stories 1-6):
1. Complete Phase 1: Setup (all 5 tasks)
2. Complete Phase 2: Foundational (all 11 tasks)
3. Complete User Stories 1-6 in sequence (37 tasks total)
4. **STOP and VALIDATE**: All basic CRUD operations working
5. User Story 7 & 8 can be completed after MVP validation

**MVP Includes**:
- Server startup with database connection ✅
- Create, read, list, update, delete tasks ✅
- User data isolation ✅
- Proper error responses ✅
- Ready for frontend integration ✅

**Post-MVP Enhancements**:
- Persistence verification testing
- Comprehensive input validation
- Documentation and polish

### Dependencies & Execution Order

**Critical Blocking Path**:
1. **Phase 1** (Setup): All 5 tasks → 5 complete
2. **Phase 2** (Foundational): All 11 tasks → 16 complete
3. **User Stories 1-6**: Sequential or parallel, in order → 53 complete
4. **User Stories 7-8**: Optional for MVP, post-validation → 71 complete
5. **Polish**: Final cleanup → 88 complete

**Parallel Execution (with team capacity)**:
- All Setup tasks marked [P] run together
- All Foundational tasks marked [P] run together
- All User Story 2+ tasks can start once Foundational + US1 complete
- Different team members can work on different user stories simultaneously

### Implementation Strategy Notes

- **Spec-Driven**: Every task maps to specific acceptance scenarios from spec.md
- **Traceability**: Each task labels its user story for cross-reference
- **Independence**: Each user story testable independently
- **Incremental**: Stop at any checkpoint to validate and demo
- **No Manual Coding**: All code generated via Claude Code agents following this plan
- **Constitution Compliance**: All code follows security (user isolation), REST semantics, and error handling principles

---

## Notes

- Each task includes exact file paths for implementation
- Dependencies shown within and between phases
- Tests are OPTIONAL (not included) - focus on implementation
- Verify each task works before moving to next
- All user isolation verified via database queries
- All error responses follow consistent format
- Ready for immediate execution via Claude Code

---

## Next Steps

1. Execute Phase 1 & 2 sequentially (setup + foundation)
2. Execute User Stories 1-6 (can be sequential or parallel with team)
3. Validate MVP completeness
4. Optional: Execute User Stories 7-8 and Polish phase
5. Commit to git with clear references to spec/plan/tasks
6. Integrate with frontend (authentication layer)
