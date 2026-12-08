from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactMetricValue(SdkBaseModel):
    """Exactly one member is set."""

    number: Optional[float] = Field(default=UNSET, alias="Number")
    """The numeric value of the metric result. For POSITION_IN_QUEUE, this represents the contact's current position in
    the queue (e.g., 3.00 means third in line). For ESTIMATED_WAIT_TIME, this represents the predicted wait time in
    seconds (e.g., 120.00 means approximately 2 minutes)."""


class ContactMetricValueDict(TypedDict):
    number: NotRequired[float]
