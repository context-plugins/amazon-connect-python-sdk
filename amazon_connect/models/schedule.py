from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Schedule(SdkBaseModel):
    start_time: RFC3339DateTime = Field(alias="startTime")
    end_time: RFC3339DateTime = Field(alias="endTime")
    refresh_frequency: Optional[str] = Field(default=UNSET, alias="refreshFrequency")


class ScheduleDict(TypedDict):
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    refresh_frequency: NotRequired[str]
