from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRealTimeContactAnalysisSegmentPostContactSummary(str, Enum):
    """Whether the summary was successfully COMPLETED or FAILED to be generated."""

    FAILED = "FAILED"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


StatusRealTimeContactAnalysisSegmentPostContactSummaryOrStr: TypeAlias = Annotated[
    StatusRealTimeContactAnalysisSegmentPostContactSummary | str,
    open_enum_validator(StatusRealTimeContactAnalysisSegmentPostContactSummary),
]
