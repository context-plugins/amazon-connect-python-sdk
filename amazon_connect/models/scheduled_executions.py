from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ScheduledExecutions(SdkBaseModel):
    next_executed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NextExecutedAt")
    """The timestamp of the next scheduled execution."""

    last_executed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastExecutedAt")
    """The timestamp of the last successful scheduled execution."""


class ScheduledExecutionsDict(TypedDict):
    next_executed_at: NotRequired[RFC3339DateTime]
    last_executed_at: NotRequired[RFC3339DateTime]
