from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .override_hour import OverrideHour, OverrideHourDict


class EffectiveOverrideHours(SdkBaseModel):
    date: Optional[str] = Field(default=UNSET, alias="Date")
    """The date that the hours of operation override applies to."""

    override_hours: Optional[list[OverrideHour]] = Field(default=UNSET, alias="OverrideHours")
    """Information about the hours of operation overrides that apply to a specific date."""


class EffectiveOverrideHoursDict(TypedDict):
    date: NotRequired[str]
    override_hours: NotRequired[list[OverrideHourDict]]
