from abc import ABC, abstractmethod
from code_evolve.tools.llm_client import LLMClient

class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.llm_client = LLMClient()
        self.llm = self.llm_client.get_llm()

    @abstractmethod
    def run(self, context: dict) -> dict:
        pass
