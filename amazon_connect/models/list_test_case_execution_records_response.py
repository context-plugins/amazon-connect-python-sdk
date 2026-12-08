from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execution_record import ExecutionRecord, ExecutionRecordDict


class ListTestCaseExecutionRecordsResponse(SdkBaseModel):
    execution_records: Optional[list[ExecutionRecord]] = Field(default=UNSET, alias="ExecutionRecords")
    """An array of test case execution record objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If there are additional results, this is the token for the next set of results."""


class ListTestCaseExecutionRecordsResponseDict(TypedDict):
    execution_records: NotRequired[list[ExecutionRecordDict]]
    next_token: NotRequired[str]
