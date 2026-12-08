from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.day_hours_of_operation_override_config import DayHoursOfOperationOverrideConfigOrStr
from .override_time_slice import OverrideTimeSlice, OverrideTimeSliceDict


class HoursOfOperationOverrideConfig(SdkBaseModel):
    day: Optional[DayHoursOfOperationOverrideConfigOrStr] = Field(default=UNSET, alias="Day")
    """The day that the hours of operation override applies to."""

    start_time: Optional[OverrideTimeSlice] = Field(default=UNSET, alias="StartTime")
    end_time: Optional[OverrideTimeSlice] = Field(default=UNSET, alias="EndTime")


class HoursOfOperationOverrideConfigDict(TypedDict):
    day: NotRequired[DayHoursOfOperationOverrideConfigOrStr]
    start_time: NotRequired[OverrideTimeSliceDict]
    end_time: NotRequired[OverrideTimeSliceDict]
