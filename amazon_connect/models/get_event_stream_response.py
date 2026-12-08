from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_connect_service_event_streams_api import StateAmazonConnectServiceEventStreamsApiOrStr
from .event_stream_destination_details import EventStreamDestinationDetails, EventStreamDestinationDetailsDict


class GetEventStreamResponse(SdkBaseModel):
    domain_name: str = Field(alias="DomainName")
    """The unique name of the domain."""

    event_stream_arn: str = Field(alias="EventStreamArn")
    """A unique identifier for the event stream."""

    created_at: RFC3339DateTime = Field(alias="CreatedAt")
    """The timestamp of when the export was created."""

    state: StateAmazonConnectServiceEventStreamsApiOrStr = Field(alias="State")
    """The operational state of destination stream for export."""

    stopped_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StoppedSince")
    """The timestamp when the State changed to STOPPED."""

    destination_details: EventStreamDestinationDetails = Field(alias="DestinationDetails")
    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The tags used to organize, track, or control access for this resource."""


class GetEventStreamResponseDict(TypedDict):
    domain_name: str
    event_stream_arn: str
    created_at: RFC3339DateTime
    state: StateAmazonConnectServiceEventStreamsApiOrStr
    stopped_since: NotRequired[RFC3339DateTime]
    destination_details: EventStreamDestinationDetailsDict
    tags: NotRequired[dict[str, str]]
