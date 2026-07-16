# Glitter

> [!WARNING]
> **Deprecated** — This project is no longer maintained.
Use the better [gitte-rs](https://github.com/GennaroBiondi/gitte-rs) instead.

A simple Python CLI tool that validates Git commit messages and branch names against the [Conventional Commits](https://www.conventionalcommits.org/) and [Conventional Branch](https://conventional-branch.github.io/) specifications.

## Install

```bash
git clone <repo-url>
cd glitter
uv sync
uv tool install .
```

This installs `glitter` as a global command.

To uninstall:
```bash
uv tool uninstall glitter
```

## Usage

Run from the root of any Git repository:

```bash
glitter
```

This will check:
- All commits on the current branch against Conventional Commits
- All branches against Conventional Branch

## What it checks

### Commits

- Valid type prefix (`feat`, `fix`, `build`, `chore`, `ci`, `docs`, `style`, `refactor`, `perf`, `test`)
- Optional scope in parentheses (e.g., `feat(scope): description`)
- Description after `: `
- No uppercase in type or scope

### Branches

- Valid type prefix (`feat`, `feature`, `fix`, `bugfix`, `hotfix`, `release`, `chore`, `ai`, `claude`, `codex`, `copilot`, `cursor`)
- Trunk branches (`main`, `master`, `develop`) are allowed as-is
- Description after `/`
- No uppercase characters

## Example output

```
Checking Commit 'feat(commit): add Commit class' [1d4ab7e]:
Checking Commit 'chore(pyright): add pyright config' [9c44e21]:
Checking Branch 'main':
Checking Branch 'feature/add-login':
Checking Branch 'INVALID-BRANCH':
  Warning: Branch doesn't respect conventional branch specs:
    FOUND_UPPERCASE: Found uppercase character in branch name!
```

## Dependencies

- [pygit2](https://www.pygit2.org/) — Git repository access
- [rich](https://github.com/Textualize/rich) — Colored terminal output
