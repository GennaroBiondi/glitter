from enum import Enum

class CommitInvalidReason(Enum):
    FOUND_UPPERCASE_IN_TYPE = "Found uppercase character in commit type!"
    FOUND_UPPERCASE_IN_SCOPE = "Found uppercase character in commit scope!"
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
        self.raw_name = raw_name
        
        paren_idx = raw_name.find('(')
        colon_idx = raw_name.find(':')
        end_commit_type = paren_idx if paren_idx != -1 else colon_idx
        commit_type_str: str = raw_name[0:end_commit_type]

        try:
            self.commit_type = CommitType.from_str(commit_type_str)
        except ValueError:
            raise InvalidCommit(CommitInvalidReason.NO_TYPE)

        if any(c.isupper() for c in commit_type_str):
            raise InvalidCommit(CommitInvalidReason.FOUND_UPPERCASE_IN_TYPE)

        begin_scope_index: int = raw_name.find('(')
        end_scope_index: int = raw_name.find(')')

        if begin_scope_index != -1 and end_scope_index != -1:
            self.scope = raw_name[begin_scope_index + 1:end_scope_index]
            if any(c.isupper() for c in self.scope):
                raise InvalidCommit(CommitInvalidReason.FOUND_UPPERCASE_IN_SCOPE)

        first_colon_index: int = raw_name.find(': ')

        if first_colon_index == -1:
            raise InvalidCommit(CommitInvalidReason.NO_DESCRIPTION)

        self.description = raw_name[first_colon_index + 2:]
