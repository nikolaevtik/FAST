from pydantic import BaseModel, ConfigDict
from typing import Optional

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    is_completed: bool = False

# Схема для создания задачи (используется в роутере и репозитории)
class TaskCreate(TaskBase):
    pass

# Схема для обновления (все поля опциональны)
class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None

# Полная схема с ID (возвращается клиенту)
class Task(TaskBase):
    id: int
    model_config = ConfigDict(from_attributes=True)   # для Pydantic v2

# Алиас для удобства (если хотите использовать имя TaskAdd)
# Можно не создавать, а везде использовать TaskCreate
TaskAdd = TaskCreate   # если привыкли к TaskAdd – раскомментируйте