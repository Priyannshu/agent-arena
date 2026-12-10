from abc import ABC, abstractmethod
from agent_arena.model_adapters.models import ModelResponse
from agent_arena.agents.config import ExecutionConfig

class BaseModelAdapter(ABC):

    @abstractmethod
    def generate(self, messages : list[dict] ,tools: list[dict] | None = None, temperature: float = ExecutionConfig.temperature) -> ModelResponse:
        pass
