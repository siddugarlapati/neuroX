from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from core.auth import require_query_owner
from schemas.memory import MemoryCreate, MemoryUpdate, MemoryResponse
from services.memory_service import MemoryService

router = APIRouter(prefix="/memory", tags=["Memory"], dependencies=[Depends(require_query_owner)])

@router.post("", response_model=MemoryResponse)
def create_memory(user_id: int, memory_data: MemoryCreate, db: Session = Depends(get_db)):
    service = MemoryService(db)
    return service.create_memory(user_id, memory_data)

@router.get("", response_model=list[MemoryResponse])
def search_memory(user_id: int, memory_type: str = None, db: Session = Depends(get_db)):
    service = MemoryService(db)
    return service.search_memory(user_id, memory_type)

@router.put("/{mem_id}", response_model=MemoryResponse)
def update_memory(mem_id: int, user_id: int, memory_data: MemoryUpdate, db: Session = Depends(get_db)):
    service = MemoryService(db)
    mem = service.update_memory(mem_id, user_id, memory_data)
    if not mem:
        raise HTTPException(status_code=404, detail="Memory not found")
    return mem

@router.delete("/{mem_id}")
def delete_memory(mem_id: int, user_id: int, db: Session = Depends(get_db)):
    service = MemoryService(db)
    success = service.delete_memory(mem_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Memory not found")
    return {"status": "deleted"}
