from langchain_openai import ChatOpenAI
from code_evolve.config import Config

class LLMClient:
    def __init__(self):
        self.llm = ChatOpenAI(
            api_key=Config.OPENAI_API_KEY,
            base_url=Config.OPENAI_API_BASE,
            model=Config.MODEL_NAME,
            temperature=0
        )

    def get_llm(self):
        return self.llm
