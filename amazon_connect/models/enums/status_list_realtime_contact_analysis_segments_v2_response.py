from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListRealtimeContactAnalysisSegmentsV2Response(str, Enum):
    """Status of real-time contact analysis."""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


StatusListRealtimeContactAnalysisSegmentsV2ResponseOrStr: TypeAlias = Annotated[
    StatusListRealtimeContactAnalysisSegmentsV2Response | str,
    open_enum_validator(StatusListRealtimeContactAnalysisSegmentsV2Response),
]
