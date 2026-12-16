from pydantic import BaseModel, Field
from typing import Literal

TaskCategory = Literal[
    "research", "analysis", "draft", "quality_review", "planning", "report"
]

class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    description: str = Field(min_length=3, max_length=3000)
    requested_agent: str
    category: TaskCategory
    requires_human_review: bool = True

class TaskOut(BaseModel):
    task_id: str
    title: str
    description: str
    requested_agent: str
    assigned_agent: str
    status: str
    category: str
    simulation_only: bool = True
    result: str | None = None
