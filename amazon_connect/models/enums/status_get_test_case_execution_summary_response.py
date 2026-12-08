from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetTestCaseExecutionSummaryResponse(str, Enum):
    """The status of the test case execution."""

    INITIATED = "INITIATED"
    PASSED = "PASSED"
    FAILED = "FAILED"
    IN_PROGRESS = "IN_PROGRESS"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusGetTestCaseExecutionSummaryResponseOrStr: TypeAlias = Annotated[
    StatusGetTestCaseExecutionSummaryResponse | str, open_enum_validator(StatusGetTestCaseExecutionSummaryResponse)
]
