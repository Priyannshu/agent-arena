from agent_arena.tools.registry import ToolRegistry
from agent_arena.tools.builtin.calculator import (add_tool, sub_tool, mul_tool, div_tool)
from agent_arena.tools.registry import ToolRegistry

def create_default_registry()-> ToolRegistry:
    registry = ToolRegistry()
    registry.register(add_tool)
    registry.register(sub_tool)
    registry.register(mul_tool)
    registry.register(div_tool)
    return registry