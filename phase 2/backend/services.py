from typing import List, Optional
import uuid
from datetime import datetime
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from models import Task
from schemas import TaskCreate, TaskUpdate
from exceptions import TaskNotFoundError

class TaskService:
    @staticmethod
    async def create_task(session: AsyncSession, user_id: str, task_in: TaskCreate) -> Task:
        if not task_in.title:
            raise ValueError("Title cannot be empty")

        task = Task(
            user_id=user_id,
            title=task_in.title,
            description=task_in.description
        )
        session.add(task)
        await session.commit()
        await session.refresh(task)
        return task

    @staticmethod
    async def get_tasks(session: AsyncSession, user_id: str) -> List[Task]:
        statement = select(Task).where(Task.user_id == user_id).order_by(Task.created_at.desc())
        result = await session.execute(statement)
        return result.scalars().all()

    @staticmethod
    async def get_task(session: AsyncSession, user_id: str, task_id: uuid.UUID) -> Task:
        statement = select(Task).where(Task.user_id == user_id, Task.id == task_id)
        result = await session.execute(statement)
        task = result.scalar_one_or_none()

        if not task:
            raise TaskNotFoundError(f"Task with id {task_id} not found for this user")

        return task

    @staticmethod
    async def update_task(session: AsyncSession, user_id: str, task_id: uuid.UUID, updates: TaskUpdate) -> Task:
        task = await TaskService.get_task(session, user_id, task_id)

        update_data = updates.model_dump(exclude_unset=True)

        if "title" in update_data and not update_data["title"]:
            raise ValueError("Title cannot be empty")

        for key, value in update_data.items():
            setattr(task, key, value)

        task.updated_at = datetime.utcnow()
        session.add(task)
        await session.commit()
        await session.refresh(task)
        return task

    @staticmethod
    async def delete_task(session: AsyncSession, user_id: str, task_id: uuid.UUID) -> None:
        task = await TaskService.get_task(session, user_id, task_id)

        await session.delete(task)
        await session.commit()
