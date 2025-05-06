"""
Base class for all tools.
"""
from abc import ABC, abstractmethod

class ToolBase(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def run(self, input_data):
        pass
