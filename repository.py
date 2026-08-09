from sqlalchemy import select
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession

from models.tasks import TasksModel
from schemas.task import TaskCreate   # или TaskAdd – смотрите выше

class TaskRepository:
    @classmethod
    async def add_one(cls, data: TaskCreate, session: AsyncSession) -> TasksModel:
        task_dict = data.model_dump()          # превращаем Pydantic в dict
        task = TasksModel(**task_dict)         # создаём модель
        session.add(task)
        await session.commit()
        await session.refresh(task)
        return task

    @classmethod
    async def find_all(cls, session: AsyncSession) -> List[TasksModel]:
        query = select(TasksModel)
        result = await session.execute(query)
        return list(result.scalars().all())