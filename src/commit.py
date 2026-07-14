from enum import Enum

class CommitInvalidReason(Enum):
    FOUND_UPPERCASE = "Found uppercase character in commit!"
    NO_TYPE = "No type found in commit!"
    NO_DESCRIPTION = "No description found in commit!"

class InvalidCommit(Exception):
    error_type: CommitInvalidReason
    reason: str

    def __init__(self, error_type: CommitInvalidReason):
        self.error_type = error_type
        self.reason = error_type.value
        super().__init__(self.error_type.name + ": " + self.reason)

class CommitType(Enum):
    FIX = "fix"
    FEAT = "feat"
    BUILD = "build"
    CHORE = "chore"
    CI = "ci"
    DOCS = "docs"
    STYLE = "style"
    REFACTOR = "refactor"
    PERF = "perf"
    TEST = "test"

    @classmethod
    def from_str(cls, s: str) -> "CommitType":
        try:
            return cls(s)
        except ValueError:
          raise ValueError(f"Invalid Commit Type: {s!r}")

class Commit:
    commit_type: CommitType
    description: str
    scope: str | None = None
    raw_name: str

    def __init__(self, raw_name: str) -> None:
        if any(c.isupper() for c in raw_name):
            raise InvalidCommit(CommitInvalidReason.FOUND_UPPERCASE)

        self.raw_name = raw_name
        
        end_commit_type: int = raw_name.find('(') or raw_name.find(':')
        commit_type_str: str = raw_name[0:end_commit_type]

        try:
            self.commit_type = CommitType.from_str(commit_type_str)
        except ValueError:
            raise InvalidCommit(CommitInvalidReason.NO_TYPE)

        begin_scope_index: int = raw_name.find('(')
        end_scope_index: int = raw_name.find(')')

        if (begin_scope_index and end_scope_index):
            self.scope = raw_name[begin_scope_index + 1:end_scope_index]

        first_colon_index: int = raw_name.find(': ')

        if not first_colon_index:
            raise InvalidCommit(CommitInvalidReason.NO_DESCRIPTION)

        self.description = raw_name[first_colon_index + 2:]
