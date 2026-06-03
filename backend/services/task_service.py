from sqlalchemy.orm import Session
from database.models import Task
from schemas.task import TaskCreate, TaskUpdate

class TaskService:
    def __init__(self, db: Session):
        self.db = db

    def get_tasks(self, user_id: int) -> list[Task]:
        return self.db.query(Task).filter(Task.user_id == user_id).all()
        
    def get_active_tasks(self, user_id: int) -> list[Task]:
        return self.db.query(Task)\
            .filter(Task.user_id == user_id, Task.status.in_(["pending", "in_progress"]))\
            .all()

    def create_task(self, user_id: int, task_data: TaskCreate) -> Task:
        task = Task(
            user_id=user_id,
            title=task_data.title,
            description=task_data.description,
            priority=task_data.priority,
            status=task_data.status,
            deadline=task_data.deadline
        )
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def update_task(self, task_id: int, user_id: int, task_data: TaskUpdate) -> Task | None:
        task = self.db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()
        if not task:
            return None
        
        update_data = task_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(task, key, value)
            
        self.db.commit()
        self.db.refresh(task)
        return task
        
    def delete_task(self, task_id: int, user_id: int) -> bool:
        task = self.db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()
        if not task:
            return False
        
        self.db.delete(task)
        self.db.commit()
        return True
