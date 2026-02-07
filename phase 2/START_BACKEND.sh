#!/bin/bash

# Start Backend Script
# This script starts the FastAPI backend server on port 8000

set -e

echo "======================================"
echo "Starting Todo API Backend"
echo "======================================"
echo ""

# Check if we're in the right directory
if [ ! -f "backend/main.py" ]; then
    echo "Error: backend/main.py not found"
    echo "Please run this script from the project root directory"
    exit 1
fi

# Navigate to backend directory
cd backend

# Check if requirements are installed
echo "Checking Python dependencies..."
if ! python -c "import fastapi" 2>/dev/null; then
    echo "Installing dependencies..."
    pip install -q -r requirements.txt
fi

echo ""
echo "======================================"
echo "Starting FastAPI Server"
echo "======================================"
echo ""
echo "API will be available at:"
echo "  - http://localhost:8000"
echo "  - API Docs: http://localhost:8000/docs"
echo "  - ReDoc: http://localhost:8000/redoc"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Start the server
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
