from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from contextlib import asynccontextmanager
from database import init_db
from api.routes import router
from exceptions import TaskNotFoundError
from auth_middleware import JWTAuthMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    print("Database connected")
    print("FastAPI app started")
    yield
    # Shutdown
    print("FastAPI app shutting down")

app = FastAPI(
    title="Todo API",
    description="Backend API for Todo Application",
    version="1.0.0",
    lifespan=lifespan
)

# Add JWT authentication middleware
# This middleware runs before endpoint handlers and verifies JWT tokens
app.add_middleware(JWTAuthMiddleware)

@app.exception_handler(TaskNotFoundError)
async def task_not_found_exception_handler(request: Request, exc: TaskNotFoundError):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"error": exc.message}
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"error": "Validation error", "details": exc.errors()}
    )

app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Welcome to Todo API"}
