from fastapi import FastAPI
from routers.task import router as tasks_router   # если файл называется task.py
from models.tasks import TasksModel              # для регистрации таблицы
from contextlib import asynccontextmanager
from database import engine, Model
import uvicorn

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
    print("База данных готова к работе")
    yield
    print("Выключение сервера")

app = FastAPI(lifespan=lifespan)
app.include_router(tasks_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
