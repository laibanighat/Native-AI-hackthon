from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
import uuid

from database import get_session
from schemas import TaskCreate, TaskResponse, TaskUpdate
from services import TaskService
from exceptions import TaskNotFoundError

router = APIRouter()

def verify_ownership(request: Request, url_user_id: str) -> str:
    """
    Verify that the authenticated user (from JWT) matches the URL user_id.

    This enforces user ownership on all protected endpoints.
    Returns 404 for cross-user access (not 403) to prevent user enumeration.

    Args:
        request: FastAPI Request with authenticated context
        url_user_id: User ID from URL path parameter

    Returns:
        Authenticated user_id if ownership verified

    Raises:
        HTTPException 404 if user_id mismatch (cross-user access)
    """
    authenticated_user_id = getattr(request.state, "user_id", None)

    if not authenticated_user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthenticated"
        )

    # Ownership check: URL user_id must match JWT user_id
    if authenticated_user_id != url_user_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Not found"
        )

    return authenticated_user_id

@router.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    return {"status": "ok"}

@router.post("/api/v1/{user_id}/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    user_id: str,
    task: TaskCreate,
    request: Request,
    session: AsyncSession = Depends(get_session)
):
    # Verify ownership: authenticated user must match URL user_id
    verify_ownership(request, user_id)

    try:
        return await TaskService.create_task(session, user_id, task)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )

@router.get("/api/v1/{user_id}/tasks", response_model=List[TaskResponse])
async def get_tasks(
    user_id: str,
    request: Request,
    session: AsyncSession = Depends(get_session)
):
    # Verify ownership: authenticated user must match URL user_id
    verify_ownership(request, user_id)

    return await TaskService.get_tasks(session, user_id)

@router.get("/api/v1/{user_id}/tasks/{task_id}", response_model=TaskResponse)
async def get_task(
    user_id: str,
    task_id: uuid.UUID,
    request: Request,
    session: AsyncSession = Depends(get_session)
):
    # Verify ownership: authenticated user must match URL user_id
    verify_ownership(request, user_id)

    try:
        return await TaskService.get_task(session, user_id, task_id)
    except TaskNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": str(e)}
        )

@router.put("/api/v1/{user_id}/tasks/{task_id}", response_model=TaskResponse)
async def update_task(
    user_id: str,
    task_id: uuid.UUID,
    updates: TaskUpdate,
    request: Request,
    session: AsyncSession = Depends(get_session)
):
    # Verify ownership: authenticated user must match URL user_id
    verify_ownership(request, user_id)

    try:
        return await TaskService.update_task(session, user_id, task_id, updates)
    except TaskNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": str(e)}
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(e)
        )

@router.delete("/api/v1/{user_id}/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id: str,
    task_id: uuid.UUID,
    request: Request,
    session: AsyncSession = Depends(get_session)
):
    # Verify ownership: authenticated user must match URL user_id
    verify_ownership(request, user_id)

    try:
        await TaskService.delete_task(session, user_id, task_id)
    except TaskNotFoundError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={"error": str(e)}
        )
