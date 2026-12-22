from sqlalchemy.orm import Session
from database.models import Conversation, Memory
from schemas.memory import MemoryCreate, MemoryUpdate

class MemoryService:
    def __init__(self, db: Session):
        self.db = db
        
    def add_message(self, user_id: int, role: str, content: str) -> Conversation:
        msg = Conversation(user_id=user_id, role=role, content=content)
        self.db.add(msg)
        self.db.commit()
        self.db.refresh(msg)
        return msg

    def add_exchange(self, user_id: int, message: str, response: str) -> None:
        self.db.add_all([
            Conversation(user_id=user_id, role="user", content=message),
            Conversation(user_id=user_id, role="assistant", content=response),
        ])
        self.db.commit()

    def get_recent_history(self, user_id: int, limit: int = 10) -> list[Conversation]:
        return self.db.query(Conversation)\
            .filter(Conversation.user_id == user_id)\
            .order_by(Conversation.timestamp.desc(), Conversation.id.desc())\
            .limit(limit)\
            .all()[::-1]  # Return in chronological order

    def create_memory(self, user_id: int, memory_data: MemoryCreate) -> Memory:
        mem = Memory(
            user_id=user_id,
            memory_type=memory_data.memory_type,
            content=memory_data.content
        )
        self.db.add(mem)
        self.db.commit()
        self.db.refresh(mem)
        return mem
        
    def search_memory(self, user_id: int, memory_type: str = None) -> list[Memory]:
        query = self.db.query(Memory).filter(Memory.user_id == user_id)
        if memory_type:
            query = query.filter(Memory.memory_type == memory_type)
        return query.all()

    def update_memory(self, mem_id: int, user_id: int, memory_data: MemoryUpdate) -> Memory | None:
        mem = self.db.query(Memory).filter(Memory.id == mem_id, Memory.user_id == user_id).first()
        if not mem:
            return None
        
        mem.content = memory_data.content
        self.db.commit()
        self.db.refresh(mem)
        return mem
        
    def delete_memory(self, mem_id: int, user_id: int) -> bool:
        mem = self.db.query(Memory).filter(Memory.id == mem_id, Memory.user_id == user_id).first()
        if not mem:
            return False
        
        self.db.delete(mem)
        self.db.commit()
        return True
