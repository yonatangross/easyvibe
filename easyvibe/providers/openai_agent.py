import os
from easyvibe.core.agent_base import AgentBase
from dotenv import load_dotenv
from agents import Agent, Runner

load_dotenv()

class OpenAIRealAgent(AgentBase):
    def __init__(self, name, tools=None, instructions="You are a helpful assistant"):
        super().__init__(name, tools)
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.agent = Agent(name=name, instructions=instructions)

    def act(self, input_data):
        print(f"[OpenAI Agent] Using API key: {self.api_key[:8]}... (hidden)")
        result = Runner.run_sync(self.agent, input_data)
        return result.final_output
