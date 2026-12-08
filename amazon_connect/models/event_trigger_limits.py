from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .period import Period, PeriodDict


class EventTriggerLimits(SdkBaseModel):
    event_expiration: Optional[int] = Field(default=UNSET, alias="EventExpiration")
    """In milliseconds. Specifies that an event will only trigger the destination if it is processed within a certain
    latency period."""

    periods: Optional[list[Period]] = Field(default=UNSET, alias="Periods")
    """A list of time periods during which the limits apply."""


class EventTriggerLimitsDict(TypedDict):
    event_expiration: NotRequired[int]
    periods: NotRequired[list[PeriodDict]]
