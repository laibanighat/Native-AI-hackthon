@echo off
REM Start Frontend Script for Windows
REM This script starts the Next.js development server on port 3000

echo ======================================
echo Starting Todo App Frontend
echo ======================================
echo.

REM Check if we're in the right directory
if not exist "frontend\package.json" (
    echo Error: frontend\package.json not found
    echo Please run this script from the project root directory
    pause
    exit /b 1
)

REM Navigate to frontend directory
cd frontend

REM Check Node.js installation
echo Checking Node.js installation...
node --version >nul 2>&1
if errorlevel 1 (
    echo Error: Node.js is not installed or not in PATH
    echo Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)

REM Install dependencies if needed
if not exist "node_modules" (
    echo Installing dependencies...
    call npm install
)

echo.
echo ======================================
echo Starting Next.js Development Server
echo ======================================
echo.
echo Frontend will be available at:
echo   - http://localhost:3000
echo.
echo Make sure the backend is running at http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the server
call npm run dev

pause
