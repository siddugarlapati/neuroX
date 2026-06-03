from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.db import get_db
from schemas.chat import ChatRequest, ChatResponse
from services.llm_service import LLMService
from services.memory_service import MemoryService
from services.goal_service import GoalService
from core.prompts import CHAT_PROMPT_TEMPLATE

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    user_id = request.user_id
    message = request.message
    
    # Store user message
    memory_service = MemoryService(db)
    memory_service.add_message(user_id, "user", message)
    
    # Retrieve active goals
    goal_service = GoalService(db)
    goals = goal_service.get_active_goals(user_id)
    goals_text = "\n".join([f"- {g.title}: {g.description or 'No desc'}" for g in goals]) if goals else "None"
    
    # Retrieve recent history (excluding the one we just inserted to avoid duplication in prompt, 
    # but for simplicity we can include it since it represents the current message, but the prompt has "User Message: {message}").
    # Let's get history minus the very last message we just inserted, or just include it all and not use {message}.
    # We will stick to prompt format.
    recent_convo = memory_service.get_recent_history(user_id, limit=11)
    
    # Exclude the very last message from history as it is used in {message}
    history_to_include = recent_convo[:-1] if recent_convo and recent_convo[-1].role == "user" and recent_convo[-1].content == message else recent_convo
    history_text = "\n".join([f"{msg.role}: {msg.content}" for msg in history_to_include]) if history_to_include else "None"
    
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
    memory_service.add_message(user_id, "assistant", response_text)
    
    return ChatResponse(response=response_text)
