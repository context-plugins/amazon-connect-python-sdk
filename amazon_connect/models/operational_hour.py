from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .override_time_slice import OverrideTimeSlice, OverrideTimeSliceDict


class OperationalHour(SdkBaseModel):
    start: Optional[OverrideTimeSlice] = Field(default=UNSET, alias="Start")
    end: Optional[OverrideTimeSlice] = Field(default=UNSET, alias="End")


class OperationalHourDict(TypedDict):
    start: NotRequired[OverrideTimeSliceDict]
    end: NotRequired[OverrideTimeSliceDict]
