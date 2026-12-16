from datetime import datetime
from enum import Enum
from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict

class TaskStatus(str, Enum):
    pending = "pending"
    assigned = "assigned"
    in_progress = "in_progress"
    review = "review"
    revision = "revision"
    approval = "approval"
    completed = "completed"
    blocked = "blocked"
    cancelled = "cancelled"

class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=200)
    description: str = Field(min_length=1, max_length=10000)
    assigned_agent_code: str = Field(pattern=r"^[A-Z][A-Z0-9_]{1,31}$")
    priority: str = Field(default="normal", pattern=r"^(low|normal|high|urgent)$")
    requires_human_approval: bool = True

class TaskRead(BaseModel):
    id: UUID
    title: str
    description: str
    assigned_agent_code: str
    status: TaskStatus
    priority: str
    requires_human_approval: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
