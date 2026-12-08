from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_initiated import StatusInitiatedOrStr


class StartTestCaseExecutionResponse(SdkBaseModel):
    test_case_execution_id: Optional[str] = Field(default=UNSET, alias="TestCaseExecutionId")
    """The identifier of the test case execution."""

    test_case_id: Optional[str] = Field(default=UNSET, alias="TestCaseId")
    """The identifier of the test case resource that was executed."""

    status: Optional[StatusInitiatedOrStr] = Field(default=UNSET, alias="Status")


class StartTestCaseExecutionResponseDict(TypedDict):
    test_case_execution_id: NotRequired[str]
    test_case_id: NotRequired[str]
    status: NotRequired[StatusInitiatedOrStr]
