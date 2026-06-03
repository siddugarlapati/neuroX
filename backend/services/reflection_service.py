from sqlalchemy.orm import Session
from database.models import Reflection
from services.llm_service import LLMService
from services.memory_service import MemoryService
from services.goal_service import GoalService
from core.prompts import REFLECTION_PROMPT_TEMPLATE

class ReflectionService:
    def __init__(self, db: Session):
        self.db = db
        self.llm_service = LLMService()
        self.memory_service = MemoryService(db)
        self.goal_service = GoalService(db)

    async def generate_reflection(self, user_id: int) -> Reflection:
        # Get active goals
        goals = self.goal_service.get_active_goals(user_id)
        goals_text = "\n".join([f"- {g.title}: {g.description or 'No desc'}" for g in goals]) if goals else "None"

        # Get recent conversation
        recent_convo = self.memory_service.get_recent_history(user_id, limit=20)
        history_text = "\n".join([f"{msg.role}: {msg.content}" for msg in recent_convo]) if recent_convo else "None"

        # Construct prompt
        prompt = REFLECTION_PROMPT_TEMPLATE.format(
            goals=goals_text,
            history=history_text
        )

        # Generate reflection
        reflection_content = await self.llm_service.generate_response(prompt)

        # Store reflection
        reflection = Reflection(user_id=user_id, content=reflection_content)
        self.db.add(reflection)
        self.db.commit()
        self.db.refresh(reflection)

        return reflection
