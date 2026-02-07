# Quick Start Guide - Todo App

## 🚀 Start in 2 Minutes (Windows)

### Step 1: Open First Terminal
```bash
cd "C:\Users\RAZA\Documents\GitHub\Native-AI-hackthon\phase 2"
START_BACKEND.bat
```

Wait for:
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Open Second Terminal
```bash
cd "C:\Users\RAZA\Documents\GitHub\Native-AI-hackthon\phase 2"
START_FRONTEND.bat
```

Wait for:
```
✓ Ready in X.Xs
- Local:        http://localhost:3000
```

### Step 3: Open Browser
Go to: **http://localhost:3000**

---

## 🚀 Start on macOS/Linux

### Step 1: Terminal 1
```bash
cd /path/to/Native-AI-hackthon/phase\ 2
bash START_BACKEND.sh
```

### Step 2: Terminal 2
```bash
cd /path/to/Native-AI-hackthon/phase\ 2
bash START_FRONTEND.sh
npm run dev
```

### Step 3: Open Browser
Go to: **http://localhost:3000**

---

## 📝 Using the App

### Sign Up
1. Click "Create Account"
2. Enter email: `test@example.com`
3. Enter password: `password123` (8+ characters)
4. Click "Create Account"

### After Signup
- ✅ Redirected to dashboard
- ✅ See "Your Tasks" section
- ✅ Empty task list (no tasks yet)

### Create a Task
1. Enter task title: "My First Task"
2. Enter description: "Learn the app"
3. Click "Create Task"
4. Task appears in list

### Manage Tasks
- ✅ Click checkbox to mark complete
- ✅ Click delete button to remove
- ✅ Click update to edit

### Sign Out
1. Click "Sign Out" button
2. Redirected to login page
3. Previous tasks require login to view

---

## ✅ What Should Work

- ✅ Can see login/signup pages
- ✅ Can create account with email & password
- ✅ Can sign in with credentials
- ✅ Can create tasks
- ✅ Can view own tasks
- ✅ Cannot see other users' tasks
- ✅ Can update tasks (mark complete/incomplete)
- ✅ Can delete tasks
- ✅ Can sign out
- ✅ Cannot access API without token

---

## 🐛 If Something Goes Wrong

### Network Error
**Problem**: "Network Error" when trying to create account
**Solution**: Make sure both terminals have servers running
- Check Terminal 1: Backend running?
- Check Terminal 2: Frontend running?

### Port Already in Use
**Problem**: "Address already in use" error
**Solution**: Kill the process using the port
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Can't Sign Up
**Problem**: "Failed to create account"
**Solution**:
- Email must be valid format (have @)
- Password must be 8+ characters
- Both fields are required

### Tasks Not Loading
**Problem**: "Failed to load tasks"
**Solution**:
- Check browser console (DevTools)
- Make sure you're signed in
- Restart frontend: `npm run dev`

---

## 📁 Project Structure

```
Phase 2/
├── frontend/                    (Next.js app on port 3000)
│   ├── app/auth/                (Login/Signup pages)
│   ├── app/dashboard/           (Task management)
│   ├── lib/auth.ts              (Authentication logic)
│   └── lib/api-client.ts        (Backend connection)
│
├── backend/                     (FastAPI on port 8000)
│   ├── main.py                  (API server)
│   ├── models.py                (Database models)
│   ├── api/routes.py            (API endpoints)
│   ├── auth_middleware.py       (JWT verification)
│   └── native_ai.db             (SQLite database)
│
├── START_BACKEND.bat            ← Run this first
├── START_FRONTEND.bat           ← Run this second
└── QUICK_START.md              ← This file
```

---

## 🔗 URLs

| Name | URL |
|------|-----|
| App | http://localhost:3000 |
| API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| API ReDoc | http://localhost:8000/redoc |

---

## 🔑 Test Credentials

Use any email/password combination:
- Email: `test@example.com`
- Password: `password123`

Each signup creates a new account with a unique JWT token.

---

## 📋 Features

✅ User Authentication
- Sign up with email/password
- Sign in with credentials
- Automatic JWT token generation
- Secure token storage

✅ Task Management
- Create tasks
- View your tasks
- Update tasks (mark complete)
- Delete tasks
- Timestamps (created/updated)

✅ Security
- User isolation (can't see other users' tasks)
- JWT verification on every request
- Cross-user access blocked (404 response)
- Generic error messages (no user enumeration)

✅ Responsive Design
- Works on mobile
- Works on tablet
- Works on desktop
- Dark/light mode support

---

## 📞 Troubleshooting

For detailed help, see: **NETWORK_ERROR_SOLUTION.md**

Quick fixes:
1. **Restart both servers** (stop and run START scripts again)
2. **Clear browser cache** (Ctrl+Shift+Delete)
3. **Check DevTools console** (F12 → Console tab)
4. **Check terminal output** for errors

---

## ✨ That's It!

You're ready to go. Just run the two scripts and open your browser.

**Questions?** See `NETWORK_ERROR_SOLUTION.md` for detailed troubleshooting.

Happy coding! 🎉
