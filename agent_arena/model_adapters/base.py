from abc import ABC, abstractmethod
from agent_arena.model_adapters.models import ModelResponse

class BaseModelAdapter(ABC):

    @abstractmethod
    def generate(self, messages : list[dict] ,tools: list[dict] | None = None) -> ModelResponse:
        pass
