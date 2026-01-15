# Native AI Todo Web App Constitution

## Core Principles

### I. Spec-Driven Development

All code implementation must originate from approved specifications and architectural plans. Features start as written requirements in `specs/*/spec.md`, progress through planning in `specs/*/plan.md`, break down into testable tasks in `specs/*/tasks.md`, and only then proceed to implementation. No manual coding is permitted; all code must be generated via Claude Code agents following these artifacts. Specifications are the source of truth for requirements and acceptance criteria.

**Key rules**:
- Every feature must be traceable to a written specification
- Implementation must never introduce scope beyond the spec
- Changes to scope require spec amendment and user approval before coding
- All acceptance criteria from specs must be verifiable

### II. Security-by-Design: Authentication & Authorization

User authentication and data isolation are non-negotiable and must be enforced at every layer. Better Auth handles user signup/signin with JWT tokens. Every API endpoint protecting user data must validate the JWT token, extract the user ID, and verify ownership. Users must never access or modify data belonging to other users. Token expiration is enforced; requests with invalid/expired tokens return 401 Unauthorized.

**Key rules**:
- JWT tokens verified on every protected request (no exceptions)
- All task operations must include user ownership check before returning/modifying data
- Invalid tokens → 401 Unauthorized, clear error message
- Token secrets stored in `.env`, never hardcoded or committed
- Each user sees only their own tasks; cross-user data access is a security violation

### III. Clarity for Technical Reviewers

Code, specs, and plans must be structured for easy review by external parties unfamiliar with the project. Every architectural decision, API endpoint, and data model must be explicitly documented. Assumptions must be stated. File references in code must use precise paths and line numbers. Complex logic requires comments explaining the "why." The project must be reproducible solely from specs, plans, and prompts—no tribal knowledge.

**Key rules**:
- All major functions include clear docstrings explaining purpose and inputs/outputs
- API endpoints documented with request/response formats and error codes
- Database schema documented with relationships and constraints
- Assumptions listed in spec "Assumptions" section
- Code references use format: `file_path:line_number`
- Complex business logic includes explanatory comments

### IV. Separation of Concerns: Layered Architecture

Frontend (Next.js), backend (FastAPI), and database (PostgreSQL) are strictly separated. Each layer has a single responsibility: frontend handles UI/UX, backend handles business logic and API contracts, database handles persistence and constraints. Data flows explicitly through API boundaries; no layer reaches across to another's implementation details. Each layer's code organization mirrors this principle—no frontend code in backend, no database queries in frontend.

**Key rules**:
- Frontend (Next.js App Router): Pages, components, hooks, client utilities only
- Backend (FastAPI): Routes, middleware, services, models, database operations only
- Database (PostgreSQL/SQLModel): Schema, migrations, constraints, relationships only
- All communication between layers goes through REST API with clear contracts
- No circular dependencies or shortcuts bypassing the API

### V. Test-First & Reproducibility

Code must be testable and reproducible. Backend endpoints are testable via OpenAPI/Swagger; frontend components are verifiable visually. Every accepted task must include acceptance tests verifying spec requirements. Tests are written before implementation (Red-Green-Refactor cycle). The system can be recreated entirely from specs, plans, prompts, and code—no manual setup steps.

**Key rules**:
- Backend: Testable via FastAPI test client or OpenAPI docs
- Frontend: Responsive on desktop and mobile; clear loading/error/empty states
- Every task includes acceptance test scenarios
- No hardcoded data; all configuration via `.env`
- Database seeds/migrations are version-controlled

### VI. Strict Technology Stack (Non-Negotiable)

The technology stack is fixed and cannot be altered mid-project. All implementation must use the approved tools for their intended purpose:

- **Frontend**: Next.js 16+ (App Router) – React-based web UI
- **Backend**: Python FastAPI – REST API server
- **ORM**: SQLModel – Type-safe database interactions
- **Database**: Neon Serverless PostgreSQL – Persistent data storage
- **Authentication**: Better Auth – JWT-based user sessions

Deviations from this stack require architectural review and explicit approval. Libraries may be added only if they solve a problem not addressed by approved tools and do not introduce circular dependencies or architectural violations.

### VII. REST API & HTTP Semantics

All API endpoints strictly follow REST principles and HTTP semantics. Endpoints are named by resource (e.g., `/api/v1/todos`), methods (GET, POST, PUT, DELETE) define operations, and status codes reflect outcomes (200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 404 Not Found, 500 Server Error). Requests and responses use JSON. API documentation is generated from FastAPI and always current. Breaking API changes increment the version number (e.g., `/api/v2/`).

**Key rules**:
- Endpoints follow pattern: `/api/v1/<resource>/<action>`
- HTTP methods: GET (retrieve), POST (create), PUT (update), DELETE (remove)
- Status codes: 200/201 (success), 400 (bad request), 401 (auth fail), 404 (not found), 500 (server error)
- Request validation via Pydantic models; validation errors return 400 with details
- All responses include `Content-Type: application/json`
- Error responses include `error` key with message and optionally `details`

### VIII. Data Persistence & No In-Memory Storage

All data must persist in Neon Serverless PostgreSQL. No in-memory caches, session stores, or temporary files replace the database as source of truth. Task data survives server restarts, deployments, and multi-instance configurations. Database migrations are version-controlled and reversible. Schema changes are documented and include migration scripts.

**Key rules**:
- All task data stored in PostgreSQL; in-memory storage only for short-lived caches
- Database migrations committed to version control (Alembic or equivalent)
- Schema includes `created_at` and `updated_at` timestamps on all tables
- Foreign keys enforce referential integrity
- Backups and data retention handled by Neon infrastructure

## Code Quality & Structure Standards

### Naming & Organization

Code follows framework conventions:

- **Backend (FastAPI)**:
  - Modules: `api/routes/`, `models/`, `services/`, `schemas/`
  - Files: Lowercase with underscores (e.g., `user_service.py`)
  - Classes: PascalCase; functions/variables: snake_case
  - Database models in `models/` inherit from SQLModel
  - Request/response schemas in `schemas/` inherit from Pydantic BaseModel

- **Frontend (Next.js)**:
  - Directory structure: `app/` for pages and layouts, `components/` for reusable UI, `hooks/` for custom hooks, `lib/` for utilities
  - Files: Match component name (e.g., `TodoList.tsx` for `<TodoList>` component)
  - Components: PascalCase for React components, camelCase for utilities

### Error Handling & User Feedback

Backend errors return appropriate HTTP status codes and JSON error objects with clear messages. Frontend displays errors gracefully, suggesting actions where applicable. Validation errors show which field failed and why. Network errors are handled with retry logic and user-friendly messaging.

**Error Response Format**:
```json
{
  "error": "Validation failed",
  "details": {
    "field": "error message"
  }
}
```

### Observability & Logging

Backend logs significant events (auth attempts, errors, state changes) using structured logging. Frontend logs to console in development; production logs are sent to monitoring service (TBD). Logs include timestamp, severity level, user context (if applicable), and message. Sensitive data (passwords, tokens) never logged.

## Development Workflow

### Feature Development Cycle

1. **Spec**: Write feature specification in `specs/<feature>/spec.md` with user stories, requirements, and success criteria
2. **Plan**: Generate architectural plan in `specs/<feature>/plan.md` with design decisions, API contracts, and database schema
3. **Tasks**: Break into specific tasks in `specs/<feature>/tasks.md` with acceptance criteria
4. **Implement**: Use Claude Code agents to generate code following tasks and plan
5. **Review**: Verify acceptance criteria; trace back to spec and plan
6. **Merge**: Commit with reference to spec/plan/tasks

### Code Review Checklist

- [ ] Code traceable to specification and plan
- [ ] All acceptance criteria from spec verified
- [ ] API endpoints match plan contract (method, path, status codes)
- [ ] Database queries filtered by authenticated user
- [ ] No hardcoded secrets or credentials
- [ ] Error handling returns correct HTTP status codes
- [ ] Tests/documentation updated
- [ ] Framework best practices followed

### Commit Message Format

```
<type>: <subject>

<body>

Spec: specs/<feature>/spec.md
Plan: specs/<feature>/plan.md
Tasks: specs/<feature>/tasks.md
```

Types: `feat` (new feature), `fix` (bug fix), `docs` (documentation), `refactor` (code restructure), `test` (tests)

## Governance

This constitution is the source of truth for project standards. All decisions, code, and artifacts must align with these principles. Amendments require documented rationale, impact analysis, and explicit approval. Version numbers follow semantic versioning: MAJOR (breaking changes), MINOR (new principles/expansions), PATCH (clarifications).

**Amendment Process**:
1. Identify principle(s) requiring change and rationale
2. Propose amendment with impact analysis
3. Seek approval (user/stakeholder decision)
4. Update constitution and version number
5. Update dependent artifacts (specs, plans, templates, docs)
6. Commit with clear message referencing amendment

**Compliance Verification**:
- Every PR must verify alignment with constitution principles
- Code reviews check against this checklist
- Specs should reference relevant principles for clarity
- Plans should document architectural trade-offs against principles

**Guidance & Runtime Reference**:
- Use `CLAUDE.md` for Claude Code development runtime guidance
- Use `spec-template.md` for specification format and examples
- Use `plan-template.md` for architectural planning
- Use `tasks-template.md` for task breakdown and acceptance criteria

**Version**: 1.0.0 | **Ratified**: 2026-01-15 | **Last Amended**: 2026-01-15
