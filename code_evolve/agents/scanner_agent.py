import os
from code_evolve.agents.base_agent import BaseAgent
from langchain.prompts import ChatPromptTemplate

class ScannerAgent(BaseAgent):
    def __init__(self):
        super().__init__("ScannerAgent")

    def run(self, context: dict) -> dict:
        repo_path = context.get("repo_path")
        print(f"[{self.name}] Scanning repository at {repo_path}...")
        
        files_to_scan = []
        for root, dirs, files in os.walk(repo_path):
            for file in files:
                if file.endswith(('.py', '.java', '.js', '.ts')):
                    files_to_scan.append(os.path.join(root, file))
        
        issues = []
        for file_path in files_to_scan[:5]: # Limit for demo
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            prompt = ChatPromptTemplate.from_template("""
            You are a senior code auditor. Analyze the following code for technical debt, 
            outdated patterns, or performance issues.
            
            File: {file_path}
            Code:
            {content}
            
            Return a list of issues in JSON format:
            [{"file": "{file_path}", "issue": "description", "priority": "high/medium/low", "suggestion": "how to fix"}]
            If no issues, return [].
            """)
            
            response = self.llm.invoke(prompt.format(file_path=file_path, content=content))
            # In a real app, we'd parse the JSON properly.
            issues.append(response.content)
            
        context["raw_issues"] = issues
        return context
