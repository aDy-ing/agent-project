import os
from code_evolve.agents.base_agent import BaseAgent
from langchain.prompts import ChatPromptTemplate

class CoderAgent(BaseAgent):
    def __init__(self):
        super().__init__("CoderAgent")

    def run(self, context: dict) -> dict:
        print(f"[{self.name}] Implementing fixes and addressing feedback...")
        plan = context.get("plan")
        previous_feedback = context.get("previous_feedback", "No previous feedback.")
        
        prompt = ChatPromptTemplate.from_template("""
        You are a senior developer tasked with implementing a code evolution plan.
        
        ### Your Task:
        1. Follow the Strategic Plan: {plan}
        2. Address Reviewer Feedback (if any): {feedback}
        
        ### Requirements:
        - Ensure the code adheres to modern best practices.
        - Maintain semantic equivalence while improving structure.
        - Provide the complete, updated file content.
        """)
        
        response = self.llm.invoke(prompt.format(plan=plan, feedback=previous_feedback))
        context["fixed_code"] = response.content
        return context
