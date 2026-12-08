from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.test_case_execution_status import TestCaseExecutionStatusOrStr


class TestCaseExecution(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The timestamp when the test case execution started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The timestamp when the test case execution ended."""

    test_case_execution_id: Optional[str] = Field(default=UNSET, alias="TestCaseExecutionId")
    """The identifier of the test case execution."""

    test_case_id: Optional[str] = Field(default=UNSET, alias="TestCaseId")
    """The identifier of the test case."""

    test_case_execution_status: Optional[TestCaseExecutionStatusOrStr] = Field(
        default=UNSET, alias="TestCaseExecutionStatus"
    )
    """The status of the test case execution."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class TestCaseExecutionDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    test_case_execution_id: NotRequired[str]
    test_case_id: NotRequired[str]
    test_case_execution_status: NotRequired[TestCaseExecutionStatusOrStr]
    tags: NotRequired[dict[str, str]]
