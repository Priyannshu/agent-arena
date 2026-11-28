from openai import OpenAI
from dotenv import load_dotenv
import os
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

class OpenAIAdapter:
    def __init__(self, model_name: str) -> None:
        self._model_name = model_name
        self._client = OpenAI(api_key=OPENAI_API_KEY)

    def generate(self, messages : list[dict]) -> str:
        response = self._client.responses.create(
            model=self._model_name,
            input=messages
        )
        return response.output_text
