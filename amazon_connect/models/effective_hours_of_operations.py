from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operational_hour import OperationalHour, OperationalHourDict


class EffectiveHoursOfOperations(SdkBaseModel):
    date: Optional[str] = Field(default=UNSET, alias="Date")
    """The date that the hours of operation or overrides applies to."""

    operational_hours: Optional[list[OperationalHour]] = Field(default=UNSET, alias="OperationalHours")
    """Information about the hours of operations with the effective override applied."""


class EffectiveHoursOfOperationsDict(TypedDict):
    date: NotRequired[str]
    operational_hours: NotRequired[list[OperationalHourDict]]
