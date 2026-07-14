from enum import Enum

class BranchInvalidReason(Enum):
    FOUND_UPPERCASE = "Found uppercase character in branch name!"
    NO_TYPE = "No type found in branch name!"
    INVALID_TYPE = "Invalid type found in branch name!"
    NO_DESCRIPTION = "No description found in branch name!"
    NO_SEPARATOR = "No '/' separator found in branch name!"

class InvalidBranch(Exception):
    error_type: BranchInvalidReason
    reason: str

    def __init__(self, error_type: BranchInvalidReason):
        self.error_type = error_type
        self.reason = error_type.value
        super().__init__(self.error_type.name + ": " + self.reason)

class BranchType(Enum):
    FIX = "fix"
    BUGFIX = "bugfix"
    HOTFIX = "hotfix"
    FEAT = "feat"
    FEATURE = "feature"
    RELEASE = "release"
    CHORE = "chore"
    AI = "ai"
    CLAUDE = "claude"
    CODEX = "codex"
    COPILOT = "copilot"
    CURSOR = "cursor"

    TRUNK = "main"
    MASTER = "master"
    DEVELOP = "develop"

    @classmethod
    def from_str(cls, s: str) -> "BranchType":
        try:
            return cls(s)
        except ValueError:
            raise ValueError(f"Invalid Branch Type: {s!r}")

    @property
    def is_trunk(self) -> bool:
        return self in (BranchType.TRUNK, BranchType.MASTER, BranchType.DEVELOP)

class Branch:
    branch_type: BranchType
    description: str
    raw_name: str

    def __init__(self, raw_name: str) -> None:
        if raw_name in ("main", "master", "develop"):
            self.branch_type = BranchType(raw_name)
            self.description = ""
            self.raw_name = raw_name
            return

        if any(c.isupper() for c in raw_name):
            raise InvalidBranch(BranchInvalidReason.FOUND_UPPERCASE)

        slash_separator_index: int = raw_name.find('/')

        if slash_separator_index == -1:
            raise InvalidBranch(BranchInvalidReason.NO_SEPARATOR)

        self.raw_name = raw_name
        branch_type_str: str = raw_name[0:slash_separator_index]

        if not branch_type_str:
            raise InvalidBranch(BranchInvalidReason.NO_TYPE)

        try:
            self.branch_type = BranchType.from_str(branch_type_str)
        except ValueError:
            raise InvalidBranch(BranchInvalidReason.INVALID_TYPE)

        branch_desc_str: str = raw_name[slash_separator_index + 1:]

        if not branch_desc_str:
            raise InvalidBranch(BranchInvalidReason.NO_DESCRIPTION)

        self.description = branch_desc_str
