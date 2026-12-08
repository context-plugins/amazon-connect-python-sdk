from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusExecutionRecord(str, Enum):
    """The status of the action execution."""

    PASSED = "PASSED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusExecutionRecordOrStr: TypeAlias = Annotated[
    StatusExecutionRecord | str, open_enum_validator(StatusExecutionRecord)
]
