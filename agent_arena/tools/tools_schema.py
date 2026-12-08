from pydantic import BaseModel, ConfigDict


class TwoINTS(BaseModel):
    model_config = ConfigDict(strict=True)

    a : int
    b: int