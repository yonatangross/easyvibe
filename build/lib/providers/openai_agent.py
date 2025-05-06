import os
from agents.core.agent_base import AgentBase
from dotenv import load_dotenv
from openai_agents import OpenAIAgent

load_dotenv()

class OpenAIRealAgent(AgentBase):
    def __init__(self, name, tools=None):
        super().__init__(name, tools)
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.agent = OpenAIAgent(api_key=self.api_key)

    def act(self, input_data):
        print(f"[OpenAI Agent] Using API key: {self.api_key[:8]}... (hidden)" )
        # This is a minimal example. You can expand with tool use, etc.
        response = self.agent.run(prompt=input_data)
        return response
