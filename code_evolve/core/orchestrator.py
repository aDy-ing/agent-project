from code_evolve.agents.scanner_agent import ScannerAgent
from code_evolve.agents.planner_agent import PlannerAgent
from code_evolve.agents.coder_agent import CoderAgent
from code_evolve.agents.reviewer_agent import ReviewerAgent

class Orchestrator:
    def __init__(self, repo_path: str):
        self.context = {"repo_path": repo_path}
        self.agents = [
            ScannerAgent(),
            PlannerAgent(),
            CoderAgent(),
            ReviewerAgent()
        ]

    def start(self):
        print("--- CodeEvolve Agent Started (Collaborative Mode) ---")
        
        # Phase 1: Contextual Awareness & Strategic Planning
        scanner = ScannerAgent()
        planner = PlannerAgent()
        
        self.context = scanner.run(self.context)
        self.context = planner.run(self.context)
        
        # Phase 2: Collaborative Execution Loop (Coder & Reviewer)
        coder = CoderAgent()
        reviewer = ReviewerAgent()
        
        max_attempts = 3
        for attempt in range(max_attempts):
            print(f"\n[Iteration {attempt + 1}] Starting implementation-review loop...")
            self.context = coder.run(self.context)
            self.context = reviewer.run(self.context)
            
            if "PASS" in self.context.get("review_result", "").upper():
                print(f"[Success] Reviewer passed the changes in iteration {attempt + 1}.")
                break
            else:
                print(f"[Feedback] Reviewer requested changes. Feeding back to Coder...")
                # Pass review feedback into the next coder run
                self.context["previous_feedback"] = self.context.get("review_result")
        
        print("\n--- Workflow Completed ---")
        return self.context
