@echo off
REM Start Backend Script for Windows
REM This script starts the FastAPI backend server on port 8000

echo ======================================
echo Starting Todo API Backend
echo ======================================
echo.

REM Check if we're in the right directory
if not exist "backend\main.py" (
    echo Error: backend\main.py not found
    echo Please run this script from the project root directory
    pause
    exit /b 1
)

REM Navigate to backend directory
cd backend

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Install dependencies if needed
echo Checking Python dependencies...
python -c "import fastapi" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -q -r requirements.txt
)

echo.
echo ======================================
echo Starting FastAPI Server
echo ======================================
echo.
echo API will be available at:
echo   - http://localhost:8000
echo   - API Docs: http://localhost:8000/docs
echo   - ReDoc: http://localhost:8000/redoc
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

pause
