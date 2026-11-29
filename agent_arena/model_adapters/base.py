from abc import ABC, abstractmethod

class BaseModelAdapter(ABC):

    @abstractmethod
    def generate(self, messages : list[dict]) -> str:
        pass
