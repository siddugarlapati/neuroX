from pydantic import BaseModel
from datetime import datetime

class ReflectionResponse(BaseModel):
    id: int
    user_id: int
    content: str
    timestamp: datetime

    class Config:
        from_attributes = True
        
class ReflectionGenerateRequest(BaseModel):
    user_id: int
