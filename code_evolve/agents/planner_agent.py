from code_evolve.agents.base_agent import BaseAgent
from langchain.prompts import ChatPromptTemplate

class PlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__("PlannerAgent")

    def run(self, context: dict) -> dict:
        print(f"[{self.name}] Analyzing dependencies and reasoning about the best refactoring path...")
        raw_issues = context.get("raw_issues", [])
        
        prompt = ChatPromptTemplate.from_template("""
        You are a Principal Software Architect. Your task is to perform a **Long-Chain Reasoning** analysis 
        of the identified issues to create a strategic evolution plan.
        
        ### Context:
        Identified Issues: {raw_issues}
        
        ### Your Reasoning Process:
        1. **Impact Analysis**: How does each issue affect system stability, scalability, and maintainability?
        2. **Dependency Mapping**: Which issues are foundational? Does fixing A make B easier or harder?
        3. **Risk Assessment**: What is the blast radius of refactoring each component?
        4. **Strategic Selection**: Choose the ONE issue that provides the highest ROI (Return on Investment).
        
        ### Output Requirement:
        Return a JSON object containing:
        - "strategic_reasoning": A detailed chain of thought explaining your choice.
        - "selected_issue": The specific issue to fix.
        - "implementation_steps": A multi-step guide for the CoderAgent.
        - "verification_criteria": What the ReviewerAgent should look for.
        """)
        
        response = self.llm.invoke(prompt.format(raw_issues="\n".join(raw_issues)))
        context["plan"] = response.content
        return context
