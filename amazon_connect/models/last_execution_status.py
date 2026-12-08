from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_status import ExecutionStatusOrStr


class LastExecutionStatus(SdkBaseModel):
    execution_status: Optional[ExecutionStatusOrStr] = Field(default=UNSET, alias="ExecutionStatus")
    """The job status enum string."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message of a job."""


class LastExecutionStatusDict(TypedDict):
    execution_status: NotRequired[ExecutionStatusOrStr]
    status_message: NotRequired[str]
