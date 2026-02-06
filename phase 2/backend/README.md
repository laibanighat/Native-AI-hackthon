# Todo API Backend

This is the backend API for the Todo application built with FastAPI, SQLModel, and async PostgreSQL/SQLite support.

## Setup

### 1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables:
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

For **local development** with SQLite:
```
DATABASE_URL=sqlite+aiosqlite:///./native_ai.db
BETTER_AUTH_SECRET=dev-secret-key-change-in-production
```

For **production** with Neon PostgreSQL:
```
DATABASE_URL=postgresql+psycopg://user:password@db.region.neon.tech/database_name
BETTER_AUTH_SECRET=your-production-secret-key
```

## Running the Backend

Start the FastAPI server with auto-reload:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Or for production:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

The server will be available at `http://localhost:8000`.

## API Documentation

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **OpenAPI JSON**: [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json)

## API Endpoints

All protected endpoints require JWT authentication via `Authorization: Bearer <token>` header.

### Health Check
- `GET /health` - Health check (no auth required)

### Tasks
- `POST /api/v1/{user_id}/tasks` - Create task (requires auth)
- `GET /api/v1/{user_id}/tasks` - List user's tasks (requires auth)
- `GET /api/v1/{user_id}/tasks/{task_id}` - Get task details (requires auth)
- `PUT /api/v1/{user_id}/tasks/{task_id}` - Update task (requires auth)
- `DELETE /api/v1/{user_id}/tasks/{task_id}` - Delete task (requires auth)

## Architecture

### Database Models
- **Task** - Represents a todo item with user ownership, timestamps, and completion status

### Key Components
- `main.py` - FastAPI application initialization and middleware setup
- `database.py` - Database engine and session management
- `models.py` - SQLModel ORM models
- `schemas.py` - Pydantic request/response schemas
- `services.py` - Business logic for task operations
- `auth_middleware.py` - JWT token verification middleware
- `api/routes.py` - API endpoint definitions
- `config.py` - Environment configuration

### Authentication Flow
1. Frontend receives JWT from Better Auth
2. Frontend sends `Authorization: Bearer <token>` header
3. Middleware verifies token signature with `BETTER_AUTH_SECRET`
4. User ID extracted from JWT claims and attached to request context
5. Endpoints verify user ownership (404 for cross-user access)

## Issues Fixed ✓

### Import Errors
- Removed unused `time` import from `auth_middleware.py`
- Removed unused `Optional` import from `services.py`

### Database Table Creation
- **Root Cause**: SQLModel metadata was empty because models weren't imported in `database.py`
- **Solution**: Added `from models import Task` to `database.py` before engine creation
- **Result**: Tables now created automatically on startup

### Dependencies
- Fixed PyJWT version (2.8.1 → 2.11.0, available version)
- Updated asyncpg to 0.31.0 (0.29.0 unavailable)
- Using psycopg 3.3.2 with asyncio support for PostgreSQL

### Configuration
- Updated `.env` to use SQLite for local development
- Updated `.env.example` with comprehensive documentation
- Ensured `BETTER_AUTH_SECRET` is consistent between frontend and backend
