from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class ReflectionResponse(BaseModel):
    id: int
    user_id: int
    content: str
    timestamp: datetime

    model_config = ConfigDict(from_attributes=True)
        
class ReflectionGenerateRequest(BaseModel):
    user_id: int = Field(gt=0)
