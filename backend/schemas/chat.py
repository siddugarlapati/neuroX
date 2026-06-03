from pydantic import BaseModel
from datetime import datetime

class ChatRequest(BaseModel):
    user_id: int
    message: str

class ChatResponse(BaseModel):
    response: str
    
class ConversationItem(BaseModel):
    id: int
    user_id: int
    role: str
    content: str
    timestamp: datetime
    
    class Config:
        from_attributes = True
