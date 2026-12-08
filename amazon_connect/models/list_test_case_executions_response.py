from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .test_case_execution import TestCaseExecution, TestCaseExecutionDict


class ListTestCaseExecutionsResponse(SdkBaseModel):
    test_case_executions: Optional[list[TestCaseExecution]] = Field(default=UNSET, alias="TestCaseExecutions")
    """An array of test case execution summary objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListTestCaseExecutionsResponseDict(TypedDict):
    test_case_executions: NotRequired[list[TestCaseExecutionDict]]
    next_token: NotRequired[str]
