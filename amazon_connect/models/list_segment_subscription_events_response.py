from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription_event_item import SubscriptionEventItem, SubscriptionEventItemDict


class ListSegmentSubscriptionEventsResponse(SdkBaseModel):
    events: Optional[list[SubscriptionEventItem]] = Field(default=UNSET, alias="Events")
    """A list of segment membership events."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to use to retrieve the next page of results."""


class ListSegmentSubscriptionEventsResponseDict(TypedDict):
    events: NotRequired[list[SubscriptionEventItemDict]]
    next_token: NotRequired[str]
