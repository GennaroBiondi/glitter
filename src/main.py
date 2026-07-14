from rich.console import Console
from pygit2.enums import SortMode
from pygit2 import Branch, Repository
from pygit2.repository import Repository
from commit import *
from branch import *

console = Console()

def check_commits(repo: Repository):
    commits_valid = True
    branches_valid = True

    commits = repo.walk(repo.head.target, SortMode.TOPOLOGICAL)
    branches = repo.branches

    for commit in commits:
        commit_msg = commit.message.strip()
        console.print(f"[purple]Checking Commit '{commit_msg}' [{commit.short_id}]:[/purple]")
        try:
            Commit(commit_msg)
        except InvalidCommit as error:
            commits_valid = False
            console.print("  [yellow][bold]Warning[/bold]: Commit doesn't respect conventional commits specs:[/yellow]")
            console.print(f"    [yellow]{error.error_type}: {error.reason}[/yellow]")

    if commits_valid:
        console.print("[green]No warnings found for the commits!")

    for branch in branches:
        branch_name = branch.strip()
        console.print(f"[purple]Checking Branch '{branch_name}':[/purple]")
        try:
            Branch(branch_name)
        except InvalidBranch as error:
            branches_valid = False
            console.print("  [yellow][bold]Warning[/bold]: Branch doesn't respect conventional commits specs:[/yellow]")
            console.print(f"    [yellow]{error.error_type}: {error.reason}[/yellow]")

    if branches_valid:
        console.print("[green]No warnings found for the branches!")

def main():
    repo = Repository(".git")
    check_commits(repo)

if __name__ == "__main__":
    main()
