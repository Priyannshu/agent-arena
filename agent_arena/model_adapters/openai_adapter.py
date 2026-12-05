from openai import OpenAI
from dotenv import load_dotenv
import os
from agent_arena.model_adapters.base import BaseModelAdapter
from agent_arena.model_adapters.models import ModelResponse, ToolCall
import json

load_dotenv(override=True)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")

class OpenAIAdapter(BaseModelAdapter):
    def __init__(self, model_name: str) -> None:
        self._model_name = model_name
        self._client = OpenAI(
            api_key=OPENAI_API_KEY,
            base_url= OPENAI_BASE_URL)

    def generate(self, messages : list[dict], tools: list[dict] | None = None) -> ModelResponse:
        openai_tools = []
        for tool in tools or []:
            openai_tools.append(
                {
                    "type":"function",
                    "function":tool
                }
            )
        response = self._client.chat.completions.create(
            model=self._model_name,
            messages=messages,
            tools=openai_tools if openai_tools else None
        )
        result = response.choices[0].message
        # return result
        tool_calls = []
        for call in result.tool_calls or []:
            openai_tool_call = ToolCall(
                id = call.id,
                name=call.function.name,
                arguments=json.loads(call.function.arguments)
            )
            tool_calls.append(openai_tool_call)

        if result.content is None and not tool_calls:
            raise ValueError("ChatGPT returned no tool calls and no text.")
        return ModelResponse(
            content=result.content,
            tool_calls=tool_calls
        )

client1 = OpenAIAdapter("mistralai/mistral-large-4-1t-a52b")


print(client1.generate([
    {"role": "user", "content": "Benefits of Amla?"}
]))