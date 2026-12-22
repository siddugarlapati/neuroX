from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Optional, Literal
from datetime import datetime

class GoalCreate(BaseModel):
    title: str = Field(min_length=1, max_length=300)
    description: Optional[str] = Field(default=None, max_length=10000)
    priority: Literal["low", "medium", "high"] = "medium"
    status: Literal["active", "completed", "archived"] = "active"

class GoalUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=300)
    description: Optional[str] = Field(default=None, max_length=10000)
    priority: Optional[Literal["low", "medium", "high"]] = None
    status: Optional[Literal["active", "completed", "archived"]] = None

    @field_validator("title", "priority", "status")
    @classmethod
    def reject_explicit_null(cls, value):
        if value is None:
            raise ValueError("Field cannot be null")
        return value

class GoalResponse(BaseModel):
    id: int
    user_id: int
    title: str
    description: Optional[str] = None
    status: str
    priority: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
