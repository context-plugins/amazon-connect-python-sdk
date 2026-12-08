from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetSegmentEstimateResponse(str, Enum):
    """The current status of the query."""

    RUNNING = "RUNNING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusGetSegmentEstimateResponseOrStr: TypeAlias = Annotated[
    StatusGetSegmentEstimateResponse | str, open_enum_validator(StatusGetSegmentEstimateResponse)
]
