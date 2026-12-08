from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_trigger_summary_item import EventTriggerSummaryItem, EventTriggerSummaryItemDict


class ListEventTriggersResponse(SdkBaseModel):
    items: Optional[list[EventTriggerSummaryItem]] = Field(default=UNSET, alias="Items")
    """The list of Event Triggers."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from the previous call to ListEventTriggers."""


class ListEventTriggersResponseDict(TypedDict):
    items: NotRequired[list[EventTriggerSummaryItemDict]]
    next_token: NotRequired[str]
