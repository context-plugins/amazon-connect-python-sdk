from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.day import DayOrStr
from .hours_of_operation_time_slice import HoursOfOperationTimeSlice, HoursOfOperationTimeSliceDict


class HoursOfOperationConfig(SdkBaseModel):
    day: DayOrStr = Field(alias="Day")
    """The day that the hours of operation applies to."""

    start_time: HoursOfOperationTimeSlice = Field(alias="StartTime")
    end_time: HoursOfOperationTimeSlice = Field(alias="EndTime")


class HoursOfOperationConfigDict(TypedDict):
    day: DayOrStr
    start_time: HoursOfOperationTimeSliceDict
    end_time: HoursOfOperationTimeSliceDict
