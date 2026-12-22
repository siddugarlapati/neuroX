from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from core.auth import require_query_owner
from schemas.task import TaskCreate, TaskUpdate, TaskResponse
from services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"], dependencies=[Depends(require_query_owner)])

@router.post("", response_model=TaskResponse)
def create_task(user_id: int, task_data: TaskCreate, db: Session = Depends(get_db)):
    service = TaskService(db)
    return service.create_task(user_id, task_data)

@router.get("", response_model=list[TaskResponse])
def get_tasks(user_id: int, active_only: bool = False, db: Session = Depends(get_db)):
    service = TaskService(db)
    if active_only:
        return service.get_active_tasks(user_id)
    return service.get_tasks(user_id)

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, user_id: int, task_data: TaskUpdate, db: Session = Depends(get_db)):
    service = TaskService(db)
    task = service.update_task(task_id, user_id, task_data)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.delete("/{task_id}")
def delete_task(task_id: int, user_id: int, db: Session = Depends(get_db)):
    service = TaskService(db)
    success = service.delete_task(task_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"status": "deleted"}
