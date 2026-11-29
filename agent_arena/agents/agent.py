from agent_arena.model_adapters.base import BaseModelAdapter
from agent_arena.model_adapters.gemini_adapter import GeminiAdapter
from agent_arena.model_adapters.openai_adapter import OpenAIAdapter


class Agent:

    def __init__(self, model: BaseModelAdapter):
        self._adapter = model
        self._history = []

    def run(self, prompt: str) -> str:
        self._history.append({"role":"user","content":prompt})
        response = self._adapter.generate(self._history)
        if response is None:
            raise ValueError(f"{self._adapter} didn't produce any text output.")
        else:
            self._history.append({"role": "assistant", "content": response})
            return response

if __name__=="__main__":
    adapter = OpenAIAdapter("mistralai/mistral-large-4-1t-a52b")
    agent = Agent(adapter)
    print(agent.run("Ask me a question!"))