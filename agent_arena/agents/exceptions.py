class AgentExecutionError(Exception):
    pass
class IterationLimitExceeded(Exception):
    pass
class ExecutionTimeout(Exception):
    pass
class InvalidModelResponse(Exception):
    pass
class ToolExecutionError(Exception):
    pass