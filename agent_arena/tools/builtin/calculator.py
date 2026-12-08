from agent_arena.tools.base import Tool
from agent_arena.tools.registry import ToolRegistry
from agent_arena.tools.tools_schema import TwoINTS

def add(a: int, b: int)->int :
    return a+b

def subtract(a:int, b: int)->int:
    return a-b

def multiply(a:int, b:int)->int:
    return a*b

def divide(a:int, b:int)->int:
    return a/b

add_tool = Tool(
    name="add",
    description="adds two integers",
    parameters=TwoINTS,
    function=add
)
sub_tool = Tool(
    name="subtract",
    description="subtracts two integers",
    parameters=TwoINTS,
    function=subtract
)
mul_tool = Tool(
    name="multiply",
    description="multiplies two integers",
    parameters=TwoINTS,
    function=multiply
)

div_tool = Tool(
    name="divide",
    description="divides two integers",
    parameters=TwoINTS,
    function=divide
)