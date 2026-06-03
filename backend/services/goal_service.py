from sqlalchemy.orm import Session
from database.models import Goal
from schemas.goal import GoalCreate, GoalUpdate

class GoalService:
    def __init__(self, db: Session):
        self.db = db

    def get_active_goals(self, user_id: int) -> list[Goal]:
        return self.db.query(Goal)\
            .filter(Goal.user_id == user_id, Goal.status == "active")\
            .all()

    def get_all_goals(self, user_id: int) -> list[Goal]:
        return self.db.query(Goal).filter(Goal.user_id == user_id).all()

    def create_goal(self, user_id: int, goal_data: GoalCreate) -> Goal:
        goal = Goal(
            user_id=user_id,
            title=goal_data.title,
            description=goal_data.description,
            priority=goal_data.priority,
            status=goal_data.status
        )
        self.db.add(goal)
        self.db.commit()
        self.db.refresh(goal)
        return goal

    def update_goal(self, goal_id: int, user_id: int, goal_data: GoalUpdate) -> Goal | None:
        goal = self.db.query(Goal).filter(Goal.id == goal_id, Goal.user_id == user_id).first()
        if not goal:
            return None
        
        update_data = goal_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(goal, key, value)
            
        self.db.commit()
        self.db.refresh(goal)
        return goal
        
    def delete_goal(self, goal_id: int, user_id: int) -> bool:
        goal = self.db.query(Goal).filter(Goal.id == goal_id, Goal.user_id == user_id).first()
        if not goal:
            return False
        
        self.db.delete(goal)
        self.db.commit()
        return True
