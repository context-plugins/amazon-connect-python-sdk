from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .destination_summary import DestinationSummary, DestinationSummaryDict
from .enums.state_amazon_connect_service_event_streams_api import StateAmazonConnectServiceEventStreamsApiOrStr


class EventStreamSummary(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The unique name of the domain."""

    event_stream_name: str = Field(alias="EventStreamName")
    """The name of the event stream."""

    event_stream_arn: str = Field(alias="EventStreamArn")
    """A unique identifier for the event stream."""

    state: StateAmazonConnectServiceEventStreamsApiOrStr = Field(alias="State")
    """The operational state of destination stream for export."""

    stopped_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StoppedSince")
    """The timestamp when the State changed to STOPPED."""

    destination_summary: Optional[DestinationSummary] = Field(default=UNSET, alias="DestinationSummary")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class EventStreamSummaryDict(TypedDict):
    domain_name: str
    event_stream_name: str
    event_stream_arn: str
    state: StateAmazonConnectServiceEventStreamsApiOrStr
    stopped_since: NotRequired[RFC3339DateTime]
    destination_summary: NotRequired[DestinationSummaryDict]
    tags: NotRequired[dict[str, str]]
