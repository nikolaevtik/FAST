from pydantic import BaseModel, Field

class STaskAdd(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, description = "Название задачи")
    description: str = Field(max_length=300,
    default=None, 
    title="Детали задачи",
    description="Здесь можно добавить **подробное** описание до 300 знаков"
)
    is_done: bool = False
    priority: int = Field(1, ge=1, le=5)