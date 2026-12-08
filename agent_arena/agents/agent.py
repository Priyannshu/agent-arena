import json
from agent_arena.model_adapters.base import BaseModelAdapter
from agent_arena.model_adapters.gemini_adapter import GeminiAdapter
from agent_arena.model_adapters.openai_adapter import OpenAIAdapter
from agent_arena.tools.default import create_default_registry
from agent_arena.tools.registry import ToolRegistry
from pydantic import BaseModel
from pprint import pprint

class Agent:

    def __init__(self, model: BaseModelAdapter, registry : ToolRegistry):
        self._adapter = model
        self._registry = registry
        self._history = []

    def run(self, prompt: str) -> str:
        self._history.append({"role":"user","content":prompt})
        print(self._registry.list_tools())
        for _ in range(10):
            response = self._adapter.generate(self._history, self._registry.list_tools())
            if not response.tool_calls:
                assistant_message = response.content
                self._history.append({
                    "role": "assistant",
                    "content": assistant_message
                })
                if assistant_message:
                    return assistant_message
                else:
                    raise ValueError("OpenAI provider didn't produce any output.")
            else:
                self._history.append({
                    "role": "assistant",
                    "content": response.content,
                    "tool_calls": response.model_dump()["tool_calls"]
                })
                tools_calls = response.tool_calls
                for call in tools_calls:
                    func_id = call.id
                    func_name = call.name
                    func_arguments = call.arguments
                    result = self._registry.execute(func_name, func_arguments)
                    self._history.append({
                        "role": "tool",
                        "tool_call_id": func_id,
                        "content": str(result)
                    })
        raise ValueError("Iteration limit reached.")



        # if response is None:
        #     raise ValueError(f"{self._adapter} didn't produce any text output.")
        # else:
        #     self._history.append({"role": "assistant", "content": response})
        #     return response

if __name__=="__main__":
    adapter = OpenAIAdapter("deepseek/deepseek-v4.1-flash")
    registry = create_default_registry()
    agent = Agent(adapter, registry=registry)
    print(agent.run(
        "Use the add tool to add 12 and 34, "
        "then multiply the result by 5 using the multiply tool."
    ))
    pprint(agent._history)
