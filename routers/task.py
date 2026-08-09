from fastapi import APIRouter
from typing import Annotated

from database import SessionDep
from schemas.task import Task, TaskCreate   # используем TaskCreate
from repository import TaskRepository

router = APIRouter(prefix="/tasks", tags=["Задачи"])

@router.post("", response_model=Task)
async def create_task(
    task: TaskCreate,
    session: SessionDep,
):
    task_model = await TaskRepository.add_one(task, session)
    return task_model

@router.get("", response_model=list[Task])
async def get_tasks(
    session: SessionDep,
):
    tasks = await TaskRepository.find_all(session)
    return tasks