from typing import Any

from agent_arena.tools.base import Tool

class ToolRegistry:
    def __init__(self) -> None:
        self._tools = {}

    def register(self, tool : Tool) -> None:
        tool_name = tool._name
        if tool_name not in self._tools:
            self._tools[tool_name] = tool
        else:
            raise ValueError("Tool already exists exists.")


    def get(self, name: str) -> Tool:
        if name not in self._tools:
            raise ValueError("Tool doesn't exists.")
        else:
            return self._tools[name]


    def execute(self, name: str, arguments: dict) -> Any:
        tool = self.get(name)
        return tool._function(**arguments)

    def list_tools(self) -> list[dict]:
        list_dict = []
        for tool in self._tools.values():
            list_dict.append({
                "name": tool._name,
                "description": tool._description,
                "parameters": tool._parameters
            })
        return list_dict

