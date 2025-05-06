from easyvibe.core.agent_base import AgentBase

class FastMCPDummyAgent(AgentBase):
    def act(self, input_data):
        # Stub for fastmcp integration
        print(f"[FastMCP Agent] Received input: {input_data}")
        return f"FastMCP agent processed: {input_data}"
