from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=50, description="Task title")
    description: str | None = Field(default=None, description="Task details")
    is_done: bool = False


class TaskResponse(TaskCreate):
    id: int
 