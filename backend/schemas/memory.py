from pydantic import BaseModel, ConfigDict, Field
from typing import Literal
from datetime import datetime

class MemoryCreate(BaseModel):
    memory_type: Literal["user_profile", "semantic", "episodic"]
    content: str = Field(min_length=1, max_length=16000)

class MemoryUpdate(BaseModel):
    content: str = Field(min_length=1, max_length=16000)

class MemoryResponse(BaseModel):
    id: int
    user_id: int
    memory_type: str
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
