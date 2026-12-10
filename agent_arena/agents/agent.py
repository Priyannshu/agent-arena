import json
import time
from typing import Any


from agent_arena.agents.trace import TraceEvent, ExecutionMetrics
from agent_arena.agents.config import ExecutionConfig
from agent_arena.model_adapters.base import BaseModelAdapter
from agent_arena.model_adapters.gemini_adapter import GeminiAdapter
from agent_arena.model_adapters.openai_adapter import OpenAIAdapter
from agent_arena.tools.default import create_default_registry
from agent_arena.tools.registry import ToolRegistry
from pydantic import BaseModel
from pprint import pprint
from agent_arena.agents.exceptions import IterationLimitExceeded,AgentExecutionError, ExecutionTimeout,InvalidModelResponse

class Agent:

    def __init__(self, model: BaseModelAdapter, registry : ToolRegistry, config: ExecutionConfig):
        self._adapter = model
        self._registry = registry
        self._history = []
        self._config = config
        self._trace = []

    def _record_event(self, event_type:str, iteration:int,
                      duration: float | None= None, metadata :dict[str,Any] | None= None)-> None:
        event = TraceEvent(
            event_type=event_type,
            timestamp= time.time(),
            iteration=iteration,
            duration=duration,
            metadata=metadata or {}
        )
        self._trace.append(event)


    def _check_timeout(self, start_time:float) ->None:
        elapsed_time = time.monotonic() - start_time
        if elapsed_time >= self._config.timeout:
            raise ExecutionTimeout("Time Limit Exceeded.")

    def run(self, prompt: str) -> str:
        self._trace = []
        self._record_event(
            event_type="run_started",
            iteration=0,
            duration=0,
            metadata={
                "prompt":prompt
            }
        )
        start_time = time.monotonic()
        self._history.append({"role":"user","content":prompt})
        print(self._registry.list_tools())
        iteration=0
        try:
            for iteration in range(1, self._config.max_iterations + 1):
                llm_started = time.monotonic()
                self._check_timeout(start_time)
                self._record_event(
                    event_type="llm_started",
                    iteration=iteration,
                    metadata={
                        "prompt": prompt
                    }
                )

                response = self._adapter.generate(self._history, self._registry.list_tools(),
                                                  temperature=self._config.temperature)
                self._record_event(
                    event_type="llm_completed",
                    iteration=iteration,
                    duration=time.monotonic() - llm_started,
                    metadata={
                        "prompt": prompt
                    }
                )
                self._check_timeout(start_time)
                if not response.tool_calls:
                    assistant_message = response.content
                    self._history.append({
                        "role": "assistant",
                        "content": assistant_message
                    })
                    if assistant_message:
                        self._record_event(
                            event_type="run_completed",
                            iteration=iteration,
                            duration=time.monotonic() - start_time,
                            metadata={
                                "response": assistant_message
                            }
                        )
                        return assistant_message
                    else:
                        raise InvalidModelResponse("Model didn't produce any output.")
                else:
                    self._history.append({
                        "role": "assistant",
                        "content": response.content,
                        "tool_calls": response.model_dump()["tool_calls"]
                    })
                    tools_calls = response.tool_calls
                    for call in tools_calls:
                        tool_started = time.monotonic()
                        self._record_event(
                            event_type="tool_started",
                            iteration=iteration,
                            metadata={
                                "tool": call.model_dump()
                            }
                        )
                        func_id = call.id
                        func_name = call.name
                        func_arguments = call.arguments
                        self._check_timeout(start_time)
                        result = self._registry.execute(func_name, func_arguments)
                        self._record_event(
                            event_type="tool_completed",
                            iteration=iteration,
                            duration=time.monotonic() - tool_started,
                            metadata={
                                "tool": call.model_dump(),
                                "result":str(result)
                            }
                        )
                        self._check_timeout(start_time)
                        self._history.append({
                            "role": "tool",
                            "tool_call_id": func_id,
                            "content": str(result)
                        })
            raise IterationLimitExceeded("Iteration limit reached.")
        except Exception as e:
            self._record_event(
                event_type="run_failed",
                iteration=iteration,
                duration=time.monotonic()-start_time,
                metadata={
                    "error_type":type(e).__name__,
                    "error_message": str(e)
                }
            )
            raise


    def get_metrics(self) -> ExecutionMetrics:
        llm_calls=0
        tool_calls=0
        total_duration=0
        llm_duration=0
        tool_duration=0
        status="not_started"
        for event in self._trace:
            if event.event_type == "llm_started":
                llm_calls +=1
            elif event.event_type == "tool_started":
                tool_calls +=1
            elif event.event_type == "tool_completed":
                tool_duration += event.duration or 0.0
            elif event.event_type =="llm_completed":
                llm_duration += event.duration or 0.0
            elif event.event_type == "run_failed":
                status = "failed"
                total_duration=event.duration
            elif event.event_type == "run_completed":
                total_duration=event.duration
                status = "completed"
            else:
                continue
        return ExecutionMetrics(
            llm_calls=llm_calls,
            tool_calls=tool_calls,
            total_duration=total_duration,
            llm_duration=llm_duration,
            tool_duration=tool_duration,
            status=status
        )

if __name__=="__main__":
    adapter = OpenAIAdapter("deepseek/deepseek-v4.1-flash")
    registry = create_default_registry()
    config = ExecutionConfig()
    agent = Agent(adapter, registry=registry,config=config)
    print(agent.run(
        "Use the add tool to add 12 and 34, "
        "then multiply the result by 5 using the multiply tool and then answer is square of the obtained number, if any of these tools are not available , do only upto those steps whose tool are available and briefly say which tool is not available.."
    ))
    print(agent.get_metrics().model_dump())
    # print(agent.get_metrics())
    # for event in agent._trace:
    #     print(event.event_type, event.duration, event.metadata)
    # pprint(agent._history)
