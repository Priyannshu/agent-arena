from dotenv import load_dotenv
from google import genai
import os
from agent_arena.model_adapters.base import BaseModelAdapter

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


class GeminiAdapter(BaseModelAdapter):
    def __init__(self, model : str) ->None:
        self._model = model
        self._client = genai.Client(
            api_key=GEMINI_API_KEY
        )

    def generate(self, messages : list[dict]) -> str:
        gemini_messages=[]
        for message in messages:
            if message["role"] == "user":
                role = message["role"]
            elif message["role"] == "assistant":
                role = "model"
            else:
                raise ValueError("Unsupported role type.")
            content = message["content"]
            d = {"role":role, "parts":[{"text":content}]}
            gemini_messages.append(d)

        response = self._client.models.generate_content(
            model = self._model,
            contents=gemini_messages
        )
        result = response.text
        if result is None:
            raise ValueError("Gemini returned no text content")
        else:
            return result

if __name__ == "__main__":
    gemini_client = GeminiAdapter("gemini-3.5-flash")
    response = gemini_client.generate([
    {"role": "user", "content": "My name is Alex."},
    {"role": "assistant", "content": "Nice to meet you."},
    {"role": "user", "content": "What is my name?"}
])
    print(response)

