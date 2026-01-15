---
id: 002
title: Create backend architecture plan
stage: plan
date: 2026-01-15
surface: agent
model: claude-haiku-4-5-20251001
feature: 002-backend-core-data
branch: 002-backend-core-data
user: raza
command: /sp.plan
labels: ["plan","architecture","backend","fastapi","sqlmodel","postgresql"]
links:
  spec: specs/002-backend-core-data/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-backend-core-data/plan.md
tests:
  - Architecture design documented with 7 implementation phases
  - Technical decisions documented with rationale
  - Application structure defined
---

## Prompt

Create detailed architectural plan for FastAPI backend implementation with SQLModel and Neon PostgreSQL:

**Goal**: Implement FastAPI backend with persistent task storage using SQLModel and Neon Serverless PostgreSQL, following approved specification with no manual coding.

**Implementation Phases**:

Phase 1: Project and environment setup
- Initialize FastAPI project structure
- Create virtual environment and dependency list
- Configure environment variables for Neon PostgreSQL connection
- Verify FastAPI app runs successfully

Phase 2: Database configuration
- Configure SQLModel engine using PostgreSQL connection string
- Implement database session management
- Initialize database metadata and table creation
- Verify database connectivity to Neon

Phase 3: Data model implementation
- Define Task SQLModel with required fields (id, user_id, title, description, completed, created_at, updated_at)
- Apply appropriate defaults and constraints
- Ensure model compatible with PostgreSQL

Phase 4: API schema and validation
- Create Pydantic request and response schemas
- Enforce required and optional fields
- Validate input data for all endpoints

Phase 5: CRUD route implementation
- Implement GET /api/v1/{user_id}/tasks
- Implement POST /api/v1/{user_id}/tasks
- Implement GET /api/v1/{user_id}/tasks/{id}
- Implement PUT /api/v1/{user_id}/tasks/{id}
- Implement DELETE /api/v1/{user_id}/tasks/{id}
- Implement PATCH /api/v1/{user_id}/tasks/{id}/complete
- Ensure all queries filtered by user_id

Phase 6: Error handling and HTTP semantics
- Return 404 for non-existent tasks
- Return 422 for invalid input
- Return 201 for successful creation
- Return 204 for successful deletion
- Ensure consistent error responses

Phase 7: Documentation and verification
- Verify OpenAPI documentation auto-generates correctly
- Test all endpoints via Swagger UI
- Confirm data persists after server restart
- Confirm no authentication logic exists

## Response snapshot

Created comprehensive architectural plan covering:

1. **7 Key Design Decisions** with rationale:
   - SQLModel ORM (combines validation + database operations)
   - User isolation at query level (defense in depth)
   - Session-per-request pattern (FastAPI best practice)
   - Centralized error handling (consistent responses)
   - Server-side timestamp management (audit trail)
   - API versioning with /api/v1/ prefix
   - Custom exception handlers for error mapping

2. **System Architecture**:
   - Clean layered architecture (HTTP → FastAPI → Service → SQLModel → PostgreSQL)
   - Dependency injection for session management
   - Service layer encapsulates business logic
   - Exception handlers for centralized error handling

3. **Application Structure**:
   ```
   backend/
   ├── main.py           # FastAPI app initialization
   ├── config.py         # Environment configuration
   ├── database.py       # SQLModel engine and sessions
   ├── models.py         # SQLModel Task model
   ├── schemas.py        # Pydantic request/response schemas
   ├── services.py       # TaskService business logic
   ├── api/routes.py     # CRUD route handlers
   ├── exceptions.py     # Custom exceptions
   └── requirements.txt
   ```

4. **SQLModel Task Model**:
   - id: UUID (primary key, auto-generated)
   - user_id: String (indexed for efficient queries)
   - title: String (max 255, required)
   - description: Optional String (max 2000)
   - completed: Boolean (default false)
   - created_at: DateTime (auto-set)
   - updated_at: DateTime (auto-update)

5. **Request/Response Schemas**:
   - TaskCreate: title (required), description (optional)
   - TaskUpdate: title, description, completed (all optional)
   - TaskResponse: Full task object with all fields

6. **Service Layer Pattern**:
   - TaskService with methods: create_task, get_tasks, get_task, update_task, delete_task, toggle_complete
   - All methods include user_id filtering
   - Proper error handling for not-found scenarios

7. **API Route Handlers**:
   - Pattern: extract user_id → validate → call service → return response
   - All endpoints defined with correct HTTP methods and status codes
   - Dependency injection for async session management

8. **Error Handling Strategy**:
   - Custom exception: TaskNotFoundError
   - Exception handlers for 404, 422, 500 responses
   - Consistent error response format: {error: string, details: object}

9. **Implementation Roadmap**:
   - 7 phases from project setup to verification
   - Testable deliverables at each phase
   - Clear success criteria

10. **Dependencies**:
    - Python packages (FastAPI, SQLModel, SQLAlchemy, psycopg, uvicorn, pydantic)
    - Environment variable: DATABASE_URL
    - Optional testing tools (pytest, httpx)

11. **Testing Strategy**:
    - Unit tests for service methods
    - Integration tests for full request-response cycles
    - Manual testing via Swagger UI
    - Data persistence and isolation verification

12. **ADRs Identified**:
    - 5 significant architectural decisions requiring documentation

## Outcome

- ✅ Impact: Architectural plan establishes clear implementation strategy with 7 testable phases, defined application structure, and specific technical patterns (SQLModel, dependency injection, exception handlers). Ready for implementation via Claude Code.
- 🧪 Tests: Plan includes comprehensive testing strategy (unit, integration, manual)
- 📁 Files:
  - specs/002-backend-core-data/plan.md (created with 400+ lines of detailed design)
  - history/prompts/002-backend-core-data/002-create-backend-plan.plan.prompt.md (PHR created)
- 🔁 Next prompts: `/sp.tasks` to break down into specific, actionable implementation tasks
- 🧠 Reflection: Plan successfully transforms specification into concrete architecture with clear layer separation (routes → service → database), documented design decisions with rationale, and practical implementation patterns (SQLModel, async sessions, exception handlers). All 6 CRUD operations + toggle mapped to routes. User isolation enforced at query level throughout. Ready for task-driven implementation.

## Evaluation notes (flywheel)

- Failure modes observed: None - plan covers all specification requirements with clear implementation strategy
- Graders run and results (PASS/FAIL): PASS - Architecture aligns with spec, security principle (user isolation), and FastAPI best practices
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to task generation with `/sp.tasks` command to break plan into specific, actionable implementation tasks
