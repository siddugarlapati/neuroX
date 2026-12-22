from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from core.auth import require_owner
from schemas.reflection import ReflectionResponse, ReflectionGenerateRequest
from services.reflection_service import ReflectionService

router = APIRouter(prefix="/reflections", tags=["Reflections"])

@router.post("/generate", response_model=ReflectionResponse)
async def generate_reflection(request: ReflectionGenerateRequest, db: Session = Depends(get_db)):
    require_owner(request.user_id)
    service = ReflectionService(db)
    reflection = await service.generate_reflection(request.user_id)
    return reflection
