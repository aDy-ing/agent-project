import git
import os

class GitTool:
    def __init__(self, repo_path: str):
        self.repo_path = repo_path
        if not os.path.exists(os.path.join(repo_path, ".git")):
            self.repo = git.Repo.init(repo_path)
        else:
            self.repo = git.Repo(repo_path)

    def create_branch(self, branch_name: str):
        new_branch = self.repo.create_head(branch_name)
        new_branch.checkout()

    def commit_changes(self, message: str):
        self.repo.git.add(A=True)
        self.repo.index.commit(message)

    def get_diff(self):
        return self.repo.git.diff()
