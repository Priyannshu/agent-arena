from pydantic import BaseModel, ConfigDict


class Add(BaseModel):
    model_config = ConfigDict(strict=True)

    a : int
    b: int