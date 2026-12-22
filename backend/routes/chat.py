from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from core.auth import require_owner
from schemas.chat import ChatRequest, ChatResponse
from services.llm_service import LLMService
from services.memory_service import MemoryService
from services.goal_service import GoalService
from core.prompts import CHAT_PROMPT_TEMPLATE

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    require_owner(request.user_id)
    user_id = request.user_id
    message = request.message
    
    memory_service = MemoryService(db)

    # Retrieve active goals
    goal_service = GoalService(db)
    goals = goal_service.get_active_goals(user_id)
    goals_text = "\n".join([f"- {g.title}: {g.description or 'No desc'}" for g in goals]) if goals else "None"
    
    recent_convo = memory_service.get_recent_history(user_id, limit=10)
    history_text = "\n".join(f"{msg.role}: {msg.content}" for msg in recent_convo) or "None"

    # Goal and history text are contextual data; do not include the current message twice.
    # Build prompt
    prompt = CHAT_PROMPT_TEMPLATE.format(
        goals=goals_text,
        history=history_text,
        message=message
    )
    
    # Get LLM response
    llm_service = LLMService()
    response_text = await llm_service.generate_response(prompt)
    
    # Store assistant response
    memory_service.add_exchange(user_id, message, response_text)
    
    return ChatResponse(response=response_text)
