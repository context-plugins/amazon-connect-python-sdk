from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventParameters(SdkBaseModel):
    event_type: str = Field(alias="EventType")
    """The type of event being tracked (e.g., 'click', 'purchase', 'view')."""

    event_value_threshold: Optional[float] = Field(default=UNSET, alias="EventValueThreshold")
    """The minimum value threshold that an event must meet to be considered valid."""

    event_weight: Optional[float] = Field(default=UNSET, alias="EventWeight")
    """The weight of the event type. A higher weight means higher importance of the event type for the created
    solution."""


class EventParametersDict(TypedDict):
    event_type: str
    event_value_threshold: NotRequired[float]
    event_weight: NotRequired[float]
