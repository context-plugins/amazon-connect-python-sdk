from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileStatus(str, Enum):
    """The current status of the attached file."""

    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"
    DRAFTING = "DRAFTING"

    __str__ = str.__str__


FileStatusOrStr: TypeAlias = Annotated[FileStatus | str, open_enum_validator(FileStatus)]
