from sqlalchemy.orm import Mapped, mapped_column
from database import Model

class TasksModel(Model):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]                 # было name → теперь title
    description: Mapped[str | None]
    is_completed: Mapped[bool] = mapped_column(default=False)