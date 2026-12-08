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

    def _convert_tools(self, tools: list[dict] | None=None) -> list[dict]:
        openai_tools=[]
        for tool in tools or []:
            openai_tools.append(
                {
                    "type":"function",
                    "function":tool
                }
            )
        return openai_tools

    def _convert_messages(self, messages):
        converted_messages = []
        for message in messages:
            openai_tool_call = []
            if message.get("tool_calls"):
                for call in message["tool_calls"]:
                    call_id = call["id"]
                    call_name = call["name"]
                    call_arguments= call["arguments"]
                    openai_tool_call.append(
                        {
                            "id":call_id,
                            "type":"function",
                            "function":{
                                "name":call_name,
                                "arguments":json.dumps(call["arguments"])
                            }
                        }
                    )
                converted_messages.append({
                    "role":"assistant",
                    "content":message["content"],
                    "tool_calls":openai_tool_call
                })
            else:
                converted_messages.append(message)
        return converted_messages

    def generate(self, messages : list[dict], tools: list[dict] | None = None) -> ModelResponse:
        openai_tools = self._convert_tools(tools)
        messages = self._convert_messages(messages)
        response = self._client.chat.completions.create(
            model=self._model_name,
            messages=messages,
            tools=openai_tools if openai_tools else None
        )
        result = response.choices[0].message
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