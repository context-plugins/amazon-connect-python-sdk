from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatus(str, Enum):
    """The job status enum string."""

    COMPLETED = "COMPLETED"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


ExecutionStatusOrStr: TypeAlias = Annotated[ExecutionStatus | str, open_enum_validator(ExecutionStatus)]
