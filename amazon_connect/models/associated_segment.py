from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_connect_service_segment_streams_api import StatusAmazonConnectServiceSegmentStreamsApiOrStr


class AssociatedSegment(SdkBaseModel):
    segment_name: Optional[str] = Field(default=UNSET, alias="SegmentName")
    """The unique name of the segment definition."""

    status: Optional[StatusAmazonConnectServiceSegmentStreamsApiOrStr] = Field(default=UNSET, alias="Status")
    """The subscription status of the segment. The following are valid values: STARTING: The segment is being prepared
    to publish membership events. RUNNING: The segment is actively publishing membership events to the stream. STOPPED:
    The segment has stopped publishing membership events. FAILED: The segment failed to publish membership events."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """An optional message providing context, such as a failure reason."""


class AssociatedSegmentDict(TypedDict):
    segment_name: NotRequired[str]
    status: NotRequired[StatusAmazonConnectServiceSegmentStreamsApiOrStr]
    message: NotRequired[str]
