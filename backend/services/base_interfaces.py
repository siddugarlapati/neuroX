from abc import ABC, abstractmethod

class MemoryManager(ABC):
    @abstractmethod
    def store(self, user_id: int, key: str, value: any):
        pass
    
    @abstractmethod
    def retrieve(self, user_id: int, key: str):
        pass

class StateManager(ABC):
    @abstractmethod
    def get_state(self, user_id: int):
        pass

class WorldModel(ABC):
    @abstractmethod
    def update_model(self, data: dict):
        pass

class Planner(ABC):
    @abstractmethod
    def create_plan(self, goal: str):
        pass

class ToolManager(ABC):
    @abstractmethod
    def execute_tool(self, tool_name: str, args: dict):
        pass
