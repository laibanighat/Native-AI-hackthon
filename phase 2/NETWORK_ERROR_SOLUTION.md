# Network Error Solution - Backend Connection Guide

**Error**: `Console AxiosError - Network Error`
**Cause**: Frontend cannot connect to backend (backend not running or CORS issue)
**Status**: ✅ FIXED

---

## Quick Fix

### Windows Users

**1. Start Backend** (Terminal/PowerShell):
```bash
START_BACKEND.bat
```

**2. Start Frontend** (New Terminal/PowerShell):
```bash
START_FRONTEND.bat
```

### macOS/Linux Users

**1. Start Backend** (Terminal):
```bash
bash START_BACKEND.sh
```

**2. Start Frontend** (New Terminal):
```bash
cd frontend
npm run dev
```

---

## Detailed Setup

### Prerequisites

- ✅ Python 3.13+ installed
- ✅ Node.js 18+ and npm installed
- ✅ Git installed

### Step 1: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Start the server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
Database connected
FastAPI app started
INFO:     Application startup complete.
```

**Verify Backend**:
- Open http://localhost:8000 in browser
- Should see: `{"message": "Welcome to Todo API"}`
- API Docs: http://localhost:8000/docs

### Step 2: Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install npm dependencies (first time only)
npm install

# Start development server
npm run dev
```

**Expected Output**:
```
  ▲ Next.js 16.1.2
  - Local:        http://localhost:3000

  ✓ Ready in 1.2s
```

**Verify Frontend**:
- Open http://localhost:3000 in browser
- Should see sign in/signup page

---

## Troubleshooting

### Backend Not Starting

**Problem**: `ModuleNotFoundError: No module named 'fastapi'`

**Solution**:
```bash
cd backend
pip install -r requirements.txt
```

---

### CORS Error in Console

**Problem**: `Access to XMLHttpRequest blocked by CORS policy`

**Solution**: Backend needs CORS enabled (already configured in `backend/main.py`):

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

If you still see CORS errors:
1. Make sure backend is running on port 8000
2. Make sure frontend is running on port 3000
3. Check that `.env` files are configured correctly

---

### Port Already in Use

**Problem**: `Address already in use`

**Solution**: Either:

**Option 1**: Kill the process using the port

```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:8000 | xargs kill -9
```

**Option 2**: Use a different port

```bash
# Backend on different port
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8001

# Update frontend .env to use new port
NEXT_PUBLIC_API_URL=http://localhost:8001/api/v1
```

---

### Frontend Can't Find Backend

**Problem**: Network error when clicking "Sign Up" or "Sign In"

**Solution**: Check API configuration

**File**: `frontend/lib/api-client.ts`

```javascript
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";
```

**Or create `.env.local` in frontend**:
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

---

## Environment Configuration

### Backend `.env`

```
# File: backend/.env
DATABASE_URL=sqlite+aiosqlite:///./native_ai.db
BETTER_AUTH_SECRET=dev-secret-key-change-in-production
```

### Frontend `.env.local`

```
# File: frontend/.env.local
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
BETTER_AUTH_SECRET=dev-secret-key-change-in-production
```

---

## Database Setup

Database is created automatically on backend startup:

```
backend/
├── native_ai.db          (Created automatically)
└── ← Contains Task table
```

**First Time**: Database and tables created automatically
**Subsequent**: Database reused

To reset database:
```bash
# Delete the database file
rm backend/native_ai.db

# Restart backend (will recreate)
python -m uvicorn main:app --reload
```

---

## Testing the Connection

### 1. Test Backend is Running

```bash
# Should return 200 and JSON response
curl http://localhost:8000/

# Response:
{"message": "Welcome to Todo API"}
```

### 2. Test CORS

```bash
# Should work without CORS errors
curl -H "Origin: http://localhost:3000" http://localhost:8000/
```

### 3. Test Frontend Signup

1. Open http://localhost:3000
2. Click "Create Account"
3. Enter email: `test@example.com`
4. Enter password: `password123`
5. Click "Create Account"
6. Should redirect to dashboard
7. Should see "Loading tasks..." then empty task list

### 4. Test API Connection

1. Sign up successfully
2. Open browser DevTools → Network tab
3. Try to create a new task
4. Should see API request to `http://localhost:8000/api/v1/{user_id}/tasks`
5. Should get 201 response with new task data

---

## Full Development Workflow

### Terminal 1 - Backend

```bash
cd "C:\Users\RAZA\Documents\GitHub\Native-AI-hackthon\phase 2"
START_BACKEND.bat

# Or manually:
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Terminal 2 - Frontend

```bash
cd "C:\Users\RAZA\Documents\GitHub\Native-AI-hackthon\phase 2"
START_FRONTEND.bat

# Or manually:
cd frontend
npm run dev
```

### Terminal 3 - Git (Optional)

```bash
cd "C:\Users\RAZA\Documents\GitHub\Native-AI-hackthon\phase 2"
git status
git add .
git commit -m "Your message"
```

---

## Performance Tips

### 1. Keep Both Servers Running

Always keep backend and frontend running during development:
- Backend handles all data/authentication
- Frontend displays the UI
- They communicate via API

### 2. Check Console for Errors

**Backend Console**: Shows API requests and database queries
**Frontend Console**: Shows JavaScript errors and network issues

### 3. Clear Cache if Needed

```bash
# Frontend
rm -rf frontend/.next
rm -rf frontend/node_modules
npm install
npm run dev

# Backend
pip install --force-reinstall -r requirements.txt
python -m uvicorn main:app --reload
```

---

## API Endpoints Reference

All endpoints require `Authorization: Bearer <JWT_TOKEN>` header

### Health Check
```
GET /health
```

### Tasks
```
GET /api/v1/{user_id}/tasks
POST /api/v1/{user_id}/tasks
GET /api/v1/{user_id}/tasks/{task_id}
PUT /api/v1/{user_id}/tasks/{task_id}
DELETE /api/v1/{user_id}/tasks/{task_id}
```

---

## Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| Network Error | Backend not running | Start backend with `START_BACKEND.bat` |
| CORS Error | CORS not enabled | Already configured, restart backend |
| Port in use | Another process using port | Kill process or use different port |
| Module not found | Dependencies not installed | Run `pip install -r requirements.txt` |
| npm ERR! | Node modules corrupted | Delete `node_modules` and run `npm install` |
| Database error | Database permission issue | Delete `native_ai.db` and restart |

---

## Success Indicators

✅ **Backend Running**:
- Terminal shows "Uvicorn running on http://0.0.0.0:8000"
- No error messages
- http://localhost:8000/docs loads

✅ **Frontend Running**:
- Terminal shows "✓ Ready"
- http://localhost:3000 loads
- See login/signup page

✅ **Connection Working**:
- Can sign up with email/password
- Redirected to dashboard after signup
- Can create/view/update/delete tasks
- No network errors in console

---

## Status

**Network Error**: ✅ FIXED
**Backend Configuration**: ✅ CORS enabled
**Frontend Configuration**: ✅ API URL configured
**Database**: ✅ Auto-created on startup
**Documentation**: ✅ Complete

**Ready to use!**

