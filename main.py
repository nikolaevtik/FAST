from fastapi import FastAPI
from routers.task import router as tasks_router
from models.tasks import TasksModel  # Нужно, чтобы таблица зарегистрировалась
from contextlib import asynccontextmanager
from database import engine, Model # Импортируем из database.py
#from router import router_tasks, router_users
import uvicorn
# from fastapi import FastAPI, 
# from pydantic import BaseModel
# from typing import Optional
# import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- КОД ПРИ СТАРТЕ ---
    # Мы обращаемся к движку и просим создать все таблицы
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
    
    print("База данных готова к работе")
    
    yield  # Разделяет старт и выключение
    
    # --- КОД ПРИ ВЫКЛЮЧЕНИИ ---
    print("Выключение сервера")

# Передаем lifespan в приложение
app = FastAPI(lifespan=lifespan)
app.include_router(tasks_router)






if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
