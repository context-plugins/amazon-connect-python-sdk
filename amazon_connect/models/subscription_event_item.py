from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.event import EventOrStr
from .enums.event_type import EventTypeOrStr


class SubscriptionEventItem(SdkBaseModel):
    profile_id: Optional[str] = Field(default=UNSET, alias="ProfileId")
    """The unique identifier of a customer profile."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The timestamp of when the membership change was detected."""

    event_type: Optional[EventTypeOrStr] = Field(default=UNSET, alias="EventType")
    """The type of event that triggered the membership change. The following are valid values: LIVE: Real-time event
    triggered by a profile or calculated attribute change (Classic segments only). SCHEDULE: Event generated during a
    scheduled execution."""

    event: Optional[EventOrStr] = Field(default=UNSET, alias="Event")
    """Whether the profile joined or left the segment. The following are valid values: JOINED: The profile joined the
    segment. LEFT: The profile left the segment."""


class SubscriptionEventItemDict(TypedDict):
    profile_id: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    event_type: NotRequired[EventTypeOrStr]
    event: NotRequired[EventOrStr]
