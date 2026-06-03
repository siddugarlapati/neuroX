from pydantic import BaseModel
from datetime import datetime

class MemoryCreate(BaseModel):
    memory_type: str  # user_profile, semantic, episodic
    content: str

class MemoryUpdate(BaseModel):
    content: str

class MemoryResponse(BaseModel):
    id: int
    user_id: int
    memory_type: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True
