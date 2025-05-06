"""
Base class for all agents.
"""
from abc import ABC, abstractmethod

class AgentBase(ABC):
    def __init__(self, name, tools=None):
        self.name = name
        self.tools = tools or []

    @abstractmethod
    def act(self, input_data):
        pass
