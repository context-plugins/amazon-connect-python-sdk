from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_execution_record import StatusExecutionRecordOrStr


class ExecutionRecord(SdkBaseModel):
    observation_id: Optional[str] = Field(default=UNSET, alias="ObservationId")
    """The identifier of the execution record."""

    status: Optional[StatusExecutionRecordOrStr] = Field(default=UNSET, alias="Status")
    """The status of the action execution."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The timestamp when the action was executed."""

    record: Optional[str] = Field(default=UNSET, alias="Record")
    """The details of the executed record."""


class ExecutionRecordDict(TypedDict):
    observation_id: NotRequired[str]
    status: NotRequired[StatusExecutionRecordOrStr]
    timestamp: NotRequired[RFC3339DateTime]
    record: NotRequired[str]
