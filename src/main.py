from rich.console import Console
from pygit2.enums import SortMode
from pygit2 import Repository
from pygit2.repository import Repository
from commit import *

console = Console()

def check_commits(repo: Repository):
    commits = repo.walk(repo.head.target, SortMode.TOPOLOGICAL)

    for commit in commits:
        commit_msg = commit.message.strip()
        console.print(f"[purple]Checking Commit '{commit_msg}' [{commit.short_id}]:[/purple]")
        try:
            Commit(commit_msg)
        except InvalidCommit as error:
            console.print("  [yellow][bold]Warning[/bold]: Commit doesn't respect conventional commits specs:[/yellow]")
            console.print(f"    [yellow]{error.error_type}: {error.reason}[/yellow]")

def main():
    repo = Repository(".git")
    check_commits(repo)

if __name__ == "__main__":
    main()
