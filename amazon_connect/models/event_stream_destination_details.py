from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_connect_service_event_streams_api import StatusAmazonConnectServiceEventStreamsApiOrStr


class EventStreamDestinationDetails(SdkBaseModel):
    uri: str = Field(alias="Uri")
    """The StreamARN of the destination to deliver profile events to. For example,
    arn:aws:kinesis:region:account-id:stream/stream-name."""

    status: StatusAmazonConnectServiceEventStreamsApiOrStr = Field(alias="Status")
    """The status of enabling the Kinesis stream as a destination for export."""

    unhealthy_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UnhealthySince")
    """The timestamp when the status last changed to UNHEALHY."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The human-readable string that corresponds to the error or success while enabling the streaming destination."""


class EventStreamDestinationDetailsDict(TypedDict):
    uri: str
    status: StatusAmazonConnectServiceEventStreamsApiOrStr
    unhealthy_since: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
