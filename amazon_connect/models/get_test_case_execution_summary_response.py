from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_test_case_execution_summary_response import StatusGetTestCaseExecutionSummaryResponseOrStr
from .observation_summary import ObservationSummary, ObservationSummaryDict


class GetTestCaseExecutionSummaryResponse(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The timestamp when the test case execution started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The timestamp when the test case execution ended."""

    status: Optional[StatusGetTestCaseExecutionSummaryResponseOrStr] = Field(default=UNSET, alias="Status")
    """The status of the test case execution."""

    observation_summary: Optional[ObservationSummary] = Field(default=UNSET, alias="ObservationSummary")


class GetTestCaseExecutionSummaryResponseDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusGetTestCaseExecutionSummaryResponseOrStr]
    observation_summary: NotRequired[ObservationSummaryDict]
