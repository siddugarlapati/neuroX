from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class ChatRequest(BaseModel):
    user_id: int = Field(gt=0)
    message: str = Field(min_length=1, max_length=16000)

class ChatResponse(BaseModel):
    response: str
    
class ConversationItem(BaseModel):
    id: int
    user_id: int
    role: str
    content: str
    timestamp: datetime
    
    model_config = ConfigDict(from_attributes=True)
