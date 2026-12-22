from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from core.auth import require_query_owner
from schemas.goal import GoalCreate, GoalUpdate, GoalResponse
from services.goal_service import GoalService

router = APIRouter(prefix="/goals", tags=["Goals"], dependencies=[Depends(require_query_owner)])

@router.post("", response_model=GoalResponse)
def create_goal(user_id: int, goal_data: GoalCreate, db: Session = Depends(get_db)):
    service = GoalService(db)
    return service.create_goal(user_id, goal_data)

@router.get("", response_model=list[GoalResponse])
def get_goals(user_id: int, active_only: bool = False, db: Session = Depends(get_db)):
    service = GoalService(db)
    if active_only:
        return service.get_active_goals(user_id)
    return service.get_all_goals(user_id)

@router.put("/{goal_id}", response_model=GoalResponse)
def update_goal(goal_id: int, user_id: int, goal_data: GoalUpdate, db: Session = Depends(get_db)):
    service = GoalService(db)
    goal = service.update_goal(goal_id, user_id, goal_data)
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    return goal

@router.delete("/{goal_id}")
def delete_goal(goal_id: int, user_id: int, db: Session = Depends(get_db)):
    service = GoalService(db)
    success = service.delete_goal(goal_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Goal not found")
    return {"status": "deleted"}
