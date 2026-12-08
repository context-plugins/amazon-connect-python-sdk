from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .open_hours import OpenHours, OpenHoursDict
from .restricted_periods import RestrictedPeriods, RestrictedPeriodsDict


class TimeWindow(SdkBaseModel):
    open_hours: OpenHours = Field(alias="openHours")
    """Exactly one member is set."""

    restricted_periods: Optional[RestrictedPeriods] = Field(default=UNSET, alias="restrictedPeriods")
    """Exactly one member is set."""


class TimeWindowDict(TypedDict):
    open_hours: OpenHoursDict
    restricted_periods: NotRequired[RestrictedPeriodsDict]
