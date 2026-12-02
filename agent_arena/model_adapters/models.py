from pydantic import BaseModel, Field, ConfigDict
from typing import Any

class ToolCall(BaseModel):
    model_config = ConfigDict(strict=True)
    id : str = Field(min_length=1)
    name: str = Field(min_length=1)
    arguments : dict[str,Any]

class ModelResponse(BaseModel):
    model_config = ConfigDict(strict=True)
    content: str | None = None
    tool_calls : list[ToolCall] = Field(default_factory=list)

