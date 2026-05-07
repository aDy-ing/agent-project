import sys
import os
from code_evolve.core.orchestrator import Orchestrator
from code_evolve.config import Config

def main():
    # Use config or command line arg
    repo_path = sys.argv[1] if len(sys.argv) > 1 else Config.TARGET_REPO_PATH
    
    if not os.path.exists(repo_path):
        print(f"Error: Repository path {repo_path} does not exist.")
        return

    orchestrator = Orchestrator(repo_path)
    result = orchestrator.start()
    
    print("\nFinal Summary:")
    print(f"Issues Found: {len(result.get('raw_issues', []))}")
    print(f"Review Status: {result.get('review_result')}")

if __name__ == "__main__":
    main()
