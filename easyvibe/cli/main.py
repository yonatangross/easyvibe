from easyvibe.core.registry import Registry
import sys
from easyvibe.core.registry import Registry
try:
    from easyvibe.providers.openai_agent import OpenAIRealAgent
except ImportError as e:
    print("[ERROR] Failed to import OpenAIRealAgent. Diagnostic info:")
    print(e)
    print("sys.path:", sys.path)
    print("Python executable:", sys.executable)
    sys.exit(1)
from easyvibe.providers.fastmcp_agent import FastMCPDummyAgent
from easyvibe.tools.lint import DummyLinter

if __name__ == "__main__":
    registry = Registry()
    linter = DummyLinter("linter")
    openai_agent = OpenAIRealAgent("openai_agent", tools=[linter])
    fastmcp_agent = FastMCPDummyAgent("fastmcp_agent", tools=[linter])

    registry.register_tool(linter)
    registry.register_agent(openai_agent)
    registry.register_agent(fastmcp_agent)

    # Run sample workflow: agent uses linter tool
    input_code = "def foo():\n    pass"
    print("\n--- OpenAI Agent Workflow ---")
    result = openai_agent.act(input_code)
    print(result)
    print("\n--- FastMCP Agent Workflow ---")
    result = fastmcp_agent.act(input_code)
    print(result)
