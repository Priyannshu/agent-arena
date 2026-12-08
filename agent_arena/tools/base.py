from typing import Callable, Any

from pydantic import BaseModel


class Tool:
    def __init__(self, name:str, description:str, parameters: type[BaseModel], function: Callable[...,Any]) -> None:
        self._name = name
        self._description = description
        self._parameters = parameters.model_json_schema()
        self._function = function