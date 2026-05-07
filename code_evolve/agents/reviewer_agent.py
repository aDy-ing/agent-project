from code_evolve.agents.base_agent import BaseAgent
from langchain.prompts import ChatPromptTemplate

class ReviewerAgent(BaseAgent):
    def __init__(self):
        super().__init__("ReviewerAgent")

    def run(self, context: dict) -> dict:
        print(f"[{self.name}] Reviewing changes...")
        original_plan = context.get("plan")
        fixed_code = context.get("fixed_code")
        
        prompt = ChatPromptTemplate.from_template("""
        Review the following fixed code against the original plan. 
        Does it solve the issue? Are there any new bugs?
        
        Plan: {plan}
        Fixed Code:
        {fixed_code}
        
        Return "PASS" if it's good, or "FAIL" with reasons.
        """)
        
        response = self.llm.invoke(prompt.format(plan=original_plan, fixed_code=fixed_code))
        context["review_result"] = response.content
        return context
