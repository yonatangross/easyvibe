from easyvibe.core.tool_base import ToolBase

class DummyLinter(ToolBase):
    def run(self, input_data):
        print(f"[Linter] Linting: {input_data}")
        # Dummy linting: always returns success
        return {"result": "No issues found."}
