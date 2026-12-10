from pydantic import BaseModel, ConfigDict, Field
from typing import Any

class TraceEvent(BaseModel):
    model_config = ConfigDict(strict=True)
    event_type : str = Field(min_length=1)
    timestamp : float
    iteration: int = Field(ge=0)
    duration: float| None = Field(default= None, ge=0)
    metadata : dict[str, Any] = Field(default_factory=dict)

class ExecutionMetrics(BaseModel):
    model_config = ConfigDict(strict=True)
    llm_calls : int = Field(ge=0)
    tool_calls : int = Field(ge=0)
    total_duration : float = Field(ge=0)
    llm_duration : float = Field(ge=0)
    tool_duration : float = Field(ge=0)
    status : str = Field(min_length=1)