from pydantic import BaseModel, Field


class STaskAdd(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, description="Название задачи")
    description: str | None = Field(
        None,  # ← default указывается первым аргументом, а не как именованный параметр
        max_length=300,
        description="Здесь можно добавить **подробное** описание до 300 знаков"
    )
    is_done: bool = False
    priority: int = Field(1, ge=1, le=5)  # ← здесь всё правильно



