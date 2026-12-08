from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .associated_segment import AssociatedSegment, AssociatedSegmentDict
from .enums.state_amazon_connect_service_segment_streams_api import StateAmazonConnectServiceSegmentStreamsApiOrStr


class GetStreamForSegmentsResponse(SdkBaseModel):
    associated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AssociatedAt")
    """The timestamp of when the stream was associated."""

    associated_segments: Optional[list[AssociatedSegment]] = Field(default=UNSET, alias="AssociatedSegments")
    """A list of segments currently associated with the stream and their subscription status."""

    domain_name: Optional[str] = Field(default=UNSET, alias="DomainName")
    """The unique name of the domain."""

    destination_arn: Optional[str] = Field(default=UNSET, alias="DestinationArn")
    """The Amazon Resource Name (ARN) of the Amazon Kinesis data stream receiving segment membership events."""

    destination_role_arn: Optional[str] = Field(default=UNSET, alias="DestinationRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role used for Amazon Kinesis and AWS Key Management Service (KMS)
    operations."""

    state: Optional[StateAmazonConnectServiceSegmentStreamsApiOrStr] = Field(default=UNSET, alias="State")
    """The operational state of the destination stream. The following are valid values: RUNNING: The stream is
    associated and healthy. Segment membership events are being published. UNHEALTHY: The stream is associated but
    events cannot currently be published. See FailureReason for details. STOPPED: The stream is no longer publishing
    segment membership events."""

    disassociated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DisassociatedAt")
    """The timestamp of when the stream was disassociated."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """The reason why the stream is in an unhealthy state, if applicable."""


class GetStreamForSegmentsResponseDict(TypedDict):
    associated_at: NotRequired[RFC3339DateTime]
    associated_segments: NotRequired[list[AssociatedSegmentDict]]
    domain_name: NotRequired[str]
    destination_arn: NotRequired[str]
    destination_role_arn: NotRequired[str]
    state: NotRequired[StateAmazonConnectServiceSegmentStreamsApiOrStr]
    disassociated_at: NotRequired[RFC3339DateTime]
    failure_reason: NotRequired[str]
