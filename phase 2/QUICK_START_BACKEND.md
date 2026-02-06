# Quick Start - Backend

## Prerequisites

- Python 3.13 or higher
- pip (Python package manager)

## Setup (One-time)

```bash
# Navigate to backend directory
cd backend

# Install dependencies
pip install -r requirements.txt
```

## Run Backend

**Development (with auto-reload):**
```bash
/c/Users/RAZA/AppData/Local/Programs/Python/Python313/python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Or simpler (if Python 3.13 is in PATH):
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Production:**
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## What Happens on Startup

1. ✅ FastAPI app initializes
2. ✅ Database engine created
3. ✅ **Task table automatically created** (if not exists)
4. ✅ JWT middleware loaded
5. ✅ API routes registered
6. ✅ Server listening on http://0.0.0.0:8000

## Access the Backend

| Resource | URL |
|----------|-----|
| **API Docs** | http://localhost:8000/docs |
| **ReDoc** | http://localhost:8000/redoc |
| **Health Check** | http://localhost:8000/health |
| **OpenAPI JSON** | http://localhost:8000/openapi.json |

## Health Check (with curl)

```bash
# This requires a valid JWT token (see below for generating one)
curl -H "Authorization: Bearer your-jwt-token" http://localhost:8000/health
```

## Using the API

All endpoints require JWT authentication. Example:

```bash
# Create a task
curl -X POST http://localhost:8000/api/v1/user-123/tasks \
  -H "Authorization: Bearer your-jwt-token" \
  -H "Content-Type: application/json" \
  -d '{"title": "My Task", "description": "Do something"}'

# Get all tasks
curl -X GET http://localhost:8000/api/v1/user-123/tasks \
  -H "Authorization: Bearer your-jwt-token"
```

## Database

- **Location**: `backend/native_ai.db` (SQLite)
- **Tables**: `task` (created automatically)
- **Columns**: id, user_id, title, description, completed, created_at, updated_at

## Configuration

Edit `backend/.env` to configure:

**For local development (SQLite):**
```
DATABASE_URL=sqlite+aiosqlite:///./native_ai.db
BETTER_AUTH_SECRET=dev-secret-key-change-in-production
```

**For production (Neon PostgreSQL):**
```
DATABASE_URL=postgresql+psycopg://user:password@db.region.neon.tech/database_name
BETTER_AUTH_SECRET=your-production-key
```

## Troubleshooting

**Module not found errors:**
```bash
# Make sure dependencies are installed
pip install -r requirements.txt
```

**Port 8000 already in use:**
```bash
# Use a different port
uvicorn main:app --host 0.0.0.0 --port 8001
```

**Database errors:**
```bash
# Delete the database and restart (it will recreate)
rm backend/native_ai.db
uvicorn main:app --reload
```

## Architecture

- **main.py** - FastAPI app entry point
- **database.py** - Database connection & session management
- **models.py** - SQLModel ORM models (Task table)
- **schemas.py** - Pydantic request/response schemas
- **services.py** - Business logic (TaskService)
- **auth_middleware.py** - JWT token verification
- **api/routes.py** - API endpoint definitions
- **config.py** - Environment configuration

## What's Fixed

✅ Removed unused imports (time, Optional)
✅ Fixed database table creation (models now imported before engine)
✅ Updated dependencies to compatible versions
✅ Updated configuration files with docs
✅ Backend now runs successfully with Uvicorn

## Next Steps

1. Start the backend: `uvicorn main:app --reload`
2. Connect your frontend to `http://localhost:8000`
3. Ensure frontend and backend share the same `BETTER_AUTH_SECRET`
4. Send JWT tokens in the `Authorization: Bearer <token>` header

---

For detailed information, see:
- `backend/README.md` - Full documentation
- `BACKEND_ANALYSIS.md` - Detailed analysis and fixes
- `BACKEND_FIXES_SUMMARY.txt` - Summary of all fixes
