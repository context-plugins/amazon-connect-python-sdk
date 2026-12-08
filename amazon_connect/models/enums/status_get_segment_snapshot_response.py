from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetSegmentSnapshotResponse(str, Enum):
    """The status of the asynchronous job for exporting the segment snapshot."""

    COMPLETED = "COMPLETED"
    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusGetSegmentSnapshotResponseOrStr: TypeAlias = Annotated[
    StatusGetSegmentSnapshotResponse | str, open_enum_validator(StatusGetSegmentSnapshotResponse)
]
