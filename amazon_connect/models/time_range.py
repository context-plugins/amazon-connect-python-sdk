from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimeRange(SdkBaseModel):
    start_time: str = Field(alias="startTime")
    end_time: str = Field(alias="endTime")


class TimeRangeDict(TypedDict):
    start_time: str
    end_time: str
