from openai import OpenAI
from dotenv import load_dotenv
import os
from agent_arena.model_adapters.base import BaseModelAdapter
load_dotenv(override=True)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")

class OpenAIAdapter(BaseModelAdapter):
    def __init__(self, model_name: str) -> None:
        self._model_name = model_name
        self._client = OpenAI(
            api_key=OPENAI_API_KEY,
            base_url= OPENAI_BASE_URL)

    def generate(self, messages : list[dict]) -> str:
        response = self._client.chat.completions.create(
            model=self._model_name,
            messages=messages
        )
        result = response.choices[0].message.content
        if result is not None:
            return result
        else:
            raise ValueError("OpenAI didn't produce any text output.")

client1 = OpenAIAdapter("mistralai/mistral-large-4-1t-a52b")


print(client1.generate([
    {"role": "user", "content": "What is the capital of France?"}
]))