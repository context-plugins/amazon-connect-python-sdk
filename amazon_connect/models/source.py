from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_trigger import EventTrigger, EventTriggerDict


class Source(SdkBaseModel):
    """Exactly one member is set."""

    customer_profiles_segment_arn: Optional[str] = Field(default=UNSET, alias="customerProfilesSegmentArn")
    event_trigger: Optional[EventTrigger] = Field(default=UNSET, alias="eventTrigger")


class SourceDict(TypedDict):
    customer_profiles_segment_arn: NotRequired[str]
    event_trigger: NotRequired[EventTriggerDict]
