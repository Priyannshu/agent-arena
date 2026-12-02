from typing import Callable, Any
class Tool:
    def __init__(self, name:str, description:str, parameters:dict, function: Callable[...,Any]) -> None:
        self._name = name
        self._description = description
        self._parameters = parameters
        self._function = function