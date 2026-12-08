from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.operational_status import OperationalStatusOrStr
from .override_time_slice import OverrideTimeSlice, OverrideTimeSliceDict


class OverrideHour(SdkBaseModel):
    start: Optional[OverrideTimeSlice] = Field(default=UNSET, alias="Start")
    end: Optional[OverrideTimeSlice] = Field(default=UNSET, alias="End")
    override_name: Optional[str] = Field(default=UNSET, alias="OverrideName")
    """Unique identifier name for the override."""

    operational_status: Optional[OperationalStatusOrStr] = Field(default=UNSET, alias="OperationalStatus")
    """Indicates whether the status is open or closed during the override period. This status determines how the
    override modifies the base hours of operation schedule."""


class OverrideHourDict(TypedDict):
    start: NotRequired[OverrideTimeSliceDict]
    end: NotRequired[OverrideTimeSliceDict]
    override_name: NotRequired[str]
    operational_status: NotRequired[OperationalStatusOrStr]
