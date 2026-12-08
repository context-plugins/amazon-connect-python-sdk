from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_stream_summary import EventStreamSummary, EventStreamSummaryDict


class ListEventStreamsResponse(SdkBaseModel):
    items: Optional[list[EventStreamSummary]] = Field(default=UNSET, alias="Items")
    """Contains summary information about an EventStream."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Identifies the next page of results to return."""


class ListEventStreamsResponseDict(TypedDict):
    items: NotRequired[list[EventStreamSummaryDict]]
    next_token: NotRequired[str]
