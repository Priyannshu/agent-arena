from pydantic import BaseModel, Field, ConfigDict


class ExecutionConfig(BaseModel):
    model_config = ConfigDict(strict=True)
    max_iterations : int = Field(default=10,gt=0)
    timeout : float = Field(default=60.0,gt=0)
    temperature : float = Field(default=0.7,gte=0, lte=1)