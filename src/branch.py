from enum import Enum

class BranchInvalidReason(Enum):
    FOUND_UPPERCASE = "Found uppercase character in branch name!"
    NO_TYPE = "No type found in branch name!"
    INVALID_TYPE = "Invalid type found in branch name!"
    NO_DESCRIPTION = "No description found in branch name!"
    NO_SEPARATOR = "No '/' Separator found in branch name!"

class InvalidBranch(Exception):
    error_type: BranchInvalidReason
    reason: str

    def __init__(self, error_type: BranchInvalidReason):
        self.error_type = error_type
        self.reason = error_type.value
        super().__init__(self.error_type.name + ": " + self.reason)

class BranchType(Enum):
    FIX = "fix" or "bugfix"
    HOTFIX = "hotfix"
    FEAT = "feat" or "feature"
    RELEASE = "release"
    CHORE = "chore"
    AI = "ai" or "claude" or "codex" or "copilot" or "cursor"
    TRUNK = "main" or "master" or "develop"

    @classmethod
    def from_str(cls, s: str) -> "BranchType":
        try:
            return cls(s)
        except ValueError:
          raise ValueError(f"Invalid Commit Type: {s!r}")

class Commit:
    branch_type: BranchType
    description: str
    raw_name: str

    def __init__(self, raw_name: str) -> None:
        if raw_name == "main" or raw_name == "develop" or raw_name == "master":
            self.branch_type = BranchType.TRUNK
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
        except:
            raise InvalidBranch(BranchInvalidReason.INVALID_TYPE)

        branch_desc_str: str = raw_name[slash_separator_index + 1:]

        if not branch_desc_str:
            raise InvalidBranch(BranchInvalidReason.NO_DESCRIPTION)

        self.description = branch_desc_str
