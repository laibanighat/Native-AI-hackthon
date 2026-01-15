# Todo API Backend

This is the backend API for the Todo application acting as the Phase 2 deliverable.

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Setup environment variables:
   Copy `.env.example` to `.env` and update the `DATABASE_URL` if needed.
   For local testing with SQLite, you can use:
   `DATABASE_URL=sqlite+aiosqlite:///./test.db`

## Running the Server

Start the FastAPI server:
```bash
uvicorn main:app --reload
```

The server will be available at `http://localhost:8000`.

## API Documentation

- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## Testing

Run the provided test script:
```bash
python test_script.py
```
